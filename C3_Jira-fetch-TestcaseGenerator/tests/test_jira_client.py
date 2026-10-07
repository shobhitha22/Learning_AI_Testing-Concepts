import unittest
from unittest.mock import patch

import requests

from src.jira_client import JiraError, fetch_issue, parse_issue_key


class FakeResponse:
    def __init__(self, payload, status_code=200):
        self.payload = payload
        self.status_code = status_code

    def json(self):
        return self.payload


class JiraClientTests(unittest.TestCase):
    def test_parses_one_key_case_insensitively(self):
        self.assertEqual(parse_issue_key("create cases for qa-102"), "QA-102")

    def test_rejects_missing_or_multiple_keys(self):
        with self.assertRaises(JiraError):
            parse_issue_key("create some test cases")
        with self.assertRaises(JiraError):
            parse_issue_key("compare QA-102 with APP-7")

    @patch("src.jira_client.requests.get")
    def test_fetches_and_normalizes_issue_fields(self, get):
        get.return_value = FakeResponse(
            {
                "key": "QA-102",
                "names": {"customfield_10001": "Acceptance Criteria"},
                "fields": {
                    "summary": "Update profile",
                    "description": {
                        "type": "doc",
                        "content": [{
                            "type": "paragraph",
                            "content": [{"type": "text", "text": "User can edit their name."}],
                        }],
                    },
                    "customfield_10001": "Name is required.",
                },
            }
        )

        issue = fetch_issue(
            {"jira_url": "https://example.atlassian.net/", "jira_email": "qa@example.com", "jira_api_token": "dummy"},
            "QA-102",
        )

        self.assertEqual(issue["summary"], "Update profile")
        self.assertEqual(issue["description"], "User can edit their name.")
        self.assertEqual(issue["acceptance_criteria"], "Name is required.")
        self.assertEqual(get.call_args.kwargs["auth"], ("qa@example.com", "dummy"))

    @patch("src.jira_client.requests.get")
    def test_maps_authentication_errors_without_response_body(self, get):
        get.return_value = FakeResponse({}, status_code=401)
        with self.assertRaisesRegex(JiraError, "rejected the credentials"):
            fetch_issue(
                {"jira_url": "https://example.atlassian.net", "jira_email": "qa@example.com", "jira_api_token": "dummy"},
                "QA-102",
            )

    @patch("src.jira_client.requests.get", side_effect=requests.Timeout)
    def test_maps_timeouts(self, get):
        with self.assertRaisesRegex(JiraError, "did not respond in time"):
            fetch_issue(
                {"jira_url": "https://example.atlassian.net", "jira_email": "qa@example.com", "jira_api_token": "dummy"},
                "QA-102",
            )

    @patch("src.jira_client.requests.get")
    def test_rejects_http_jira_urls_before_sending_credentials(self, get):
        with self.assertRaisesRegex(JiraError, "HTTPS Jira URL"):
            fetch_issue(
                {"jira_url": "http://example.atlassian.net", "jira_email": "qa@example.com", "jira_api_token": "dummy"},
                "QA-102",
            )
        get.assert_not_called()


if __name__ == "__main__":
    unittest.main()