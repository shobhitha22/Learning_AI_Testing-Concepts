import unittest
from unittest.mock import patch

from src.llm_client import LLMError, OllamaUnavailable, build_prompt, generate_test_cases


class LLMClientTests(unittest.TestCase):
    def test_marks_jira_content_as_untrusted(self):
        prompt = build_prompt(
            {"key": "QA-102", "summary": "Profile", "description": "Details", "acceptance_criteria": "Required"},
            "Test format",
        )
        self.assertIn("untrusted data", prompt)
        self.assertIn("<jira_issue>", prompt)
        self.assertIn("Test format", prompt)

    @patch("src.llm_client._call_groq", return_value="Groq response")
    @patch("src.llm_client._call_ollama", return_value="Local response")
    def test_ollama_success_never_calls_groq(self, call_ollama, call_groq):
        result = generate_test_cases({"llm_provider": "ollama", "groq_api_key": "dummy"}, "prompt")
        self.assertEqual(result, "Local response")
        call_ollama.assert_called_once_with("prompt")
        call_groq.assert_not_called()

    @patch("src.llm_client._call_groq", return_value="Groq response")
    @patch("src.llm_client._call_ollama", side_effect=OllamaUnavailable("offline"))
    def test_ollama_unavailable_falls_back_once(self, call_ollama, call_groq):
        result = generate_test_cases({"llm_provider": "ollama", "groq_api_key": "dummy"}, "prompt")
        self.assertEqual(result, "Groq response")
        call_ollama.assert_called_once_with("prompt")
        call_groq.assert_called_once_with("prompt", "dummy")

    @patch("src.llm_client._call_groq", return_value="Groq response")
    @patch("src.llm_client._call_ollama")
    def test_explicit_groq_skips_ollama(self, call_ollama, call_groq):
        result = generate_test_cases({"llm_provider": "groq", "groq_api_key": "dummy"}, "prompt")
        self.assertEqual(result, "Groq response")
        call_groq.assert_called_once_with("prompt", "dummy")
        call_ollama.assert_not_called()

    @patch("src.llm_client._call_groq")
    @patch("src.llm_client._call_ollama", side_effect=OllamaUnavailable("offline"))
    def test_unavailable_ollama_without_key_fails_without_groq(self, call_ollama, call_groq):
        with self.assertRaises(LLMError):
            generate_test_cases({"llm_provider": "ollama", "groq_api_key": ""}, "prompt")
        call_groq.assert_not_called()


if __name__ == "__main__":
    unittest.main()