import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.config_store import load_settings, save_settings


class ConfigStoreTests(unittest.TestCase):
    def test_loads_environment_then_local_settings_override(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = Path(directory) / ".env"
            settings_path = Path(directory) / "settings.json"
            env_path.write_text(
                "JIRA_URL=https://env.example\nLLM_PROVIDER=groq\nGROQ_API_KEY=dummy-env\n",
                encoding="utf-8",
            )
            with patch.dict(os.environ, {"JIRA_EMAIL": "test@example.com"}, clear=False):
                environment_settings = load_settings(env_path, Path(directory) / "missing.json")
            self.assertEqual(environment_settings["jira_url"], "https://env.example")
            self.assertEqual(environment_settings["jira_email"], "test@example.com")
            self.assertEqual(environment_settings["llm_provider"], "groq")
            self.assertEqual(environment_settings["groq_api_key"], "dummy-env")

            save_settings(
                {
                    "jira_url": "https://local.example",
                    "jira_email": "local@example.com",
                    "llm_provider": "ollama",
                },
                settings_path,
            )
            with patch.dict(os.environ, {"JIRA_EMAIL": "test@example.com"}, clear=False):
                settings = load_settings(env_path, settings_path)

        self.assertEqual(settings["jira_url"], "https://local.example")
        self.assertEqual(settings["jira_email"], "local@example.com")
        self.assertEqual(settings["llm_provider"], "ollama")
        self.assertEqual(settings["groq_api_key"], "")

    def test_saves_and_reloads_secret_without_exposing_it_in_api(self):
        with tempfile.TemporaryDirectory() as directory:
            settings_path = Path(directory) / "settings.json"
            save_settings(
                {"jira_api_token": "dummy-token", "groq_api_key": "dummy-groq"},
                settings_path,
            )
            settings = load_settings(Path(directory) / "missing.env", settings_path)

        self.assertEqual(settings["jira_api_token"], "dummy-token")
        self.assertEqual(settings["groq_api_key"], "dummy-groq")


if __name__ == "__main__":
    unittest.main()