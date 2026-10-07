import json
import os
import tempfile
from pathlib import Path

from dotenv import dotenv_values


PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = Path(__file__).resolve().parent / ".env"
SETTINGS_FILE = PROJECT_ROOT / ".local_settings.json"

DEFAULT_SETTINGS = {
    "jira_url": "",
    "jira_email": "",
    "jira_api_token": "",
    "llm_provider": "ollama",
    "groq_api_key": "",
}

ENV_KEYS = {
    "jira_url": "JIRA_URL",
    "jira_email": "JIRA_EMAIL",
    "jira_api_token": "JIRA_API_TOKEN",
    "llm_provider": "LLM_PROVIDER",
    "groq_api_key": "GROQ_API_KEY",
}


class ConfigError(Exception):
    """Raised when local application settings cannot be read or saved."""


def load_settings(env_path=ENV_FILE, settings_path=SETTINGS_FILE):
    env_values = dotenv_values(env_path) if Path(env_path).is_file() else {}
    settings = dict(DEFAULT_SETTINGS)

    for field, env_key in ENV_KEYS.items():
        value = os.environ.get(env_key, env_values.get(env_key))
        if value is not None:
            settings[field] = str(value)

    if Path(settings_path).is_file():
        try:
            with Path(settings_path).open("r", encoding="utf-8") as settings_file:
                local_values = json.load(settings_file)
        except (OSError, json.JSONDecodeError) as error:
            raise ConfigError(
                "Local settings could not be read. Check or remove the local settings file."
            ) from error
        if not isinstance(local_values, dict):
            raise ConfigError("Local settings have an invalid format.")
        for field in DEFAULT_SETTINGS:
            if field in local_values:
                settings[field] = str(local_values[field] or "")

    settings["llm_provider"] = settings["llm_provider"].strip().lower() or "ollama"
    if settings["llm_provider"] not in {"ollama", "groq"}:
        settings["llm_provider"] = "ollama"
    return settings


def save_settings(settings, settings_path=SETTINGS_FILE):
    provider = str(settings.get("llm_provider", "ollama")).strip().lower()
    if provider not in {"ollama", "groq"}:
        raise ConfigError("Choose Ollama or Groq as the LLM provider.")

    values = {
        field: str(settings.get(field, "") or "")
        for field in DEFAULT_SETTINGS
    }
    values["llm_provider"] = provider
    path = Path(settings_path)
    temporary_path = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as temporary_file:
            json.dump(values, temporary_file, indent=2)
            temporary_file.write("\n")
            temporary_path = Path(temporary_file.name)
        os.replace(temporary_path, path)
    except OSError as error:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise ConfigError("Local settings could not be saved.") from error