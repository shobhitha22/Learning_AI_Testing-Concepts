import re
from urllib.parse import urlsplit

import requests


ISSUE_KEY_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])[A-Z][A-Z0-9_]*-\d+(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
REQUEST_TIMEOUT_SECONDS = 20


class JiraError(Exception):
    """Raised for safe, user-displayable Jira and issue-key errors."""


def parse_issue_key(message):
    keys = list(dict.fromkeys(key.upper() for key in ISSUE_KEY_PATTERN.findall(message)))
    if not keys:
        raise JiraError("Include one Jira issue key, such as QA-102, in your request.")
    if len(keys) > 1:
        raise JiraError("Submit one Jira issue key per request.")
    return keys[0]


def _to_text(value):
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        return "\n".join(text for text in (_to_text(item) for item in value) if text)
    if isinstance(value, dict):
        if value.get("type") == "hardBreak":
            return "\n"
        if isinstance(value.get("text"), str):
            return value["text"]
        content = value.get("content")
        if content is not None:
            separator = "\n" if value.get("type") in {
                "paragraph", "heading", "listItem", "codeBlock"
            } else " "
            return separator.join(
                text for text in (_to_text(item) for item in content) if text
            )
    return ""


def _acceptance_criteria(fields, names):
    target_names = {"acceptancecriteria", "acceptancecriterion"}
    for field_id, value in fields.items():
        name = names.get(field_id, field_id)
        normalized_name = re.sub(r"[^a-z]", "", str(name).lower())
        if normalized_name in target_names:
            return _to_text(value)
    return ""


def fetch_issue(settings, issue_key):
    jira_url = str(settings.get("jira_url", "")).strip().rstrip("/")
    jira_email = str(settings.get("jira_email", "")).strip()
    jira_token = str(settings.get("jira_api_token", ""))
    if not jira_url or not jira_email or not jira_token:
        raise JiraError("Add the Jira URL, email, and API token in Settings first.")
    parsed_url = urlsplit(jira_url)
    if parsed_url.scheme.lower() != "https" or not parsed_url.netloc:
        raise JiraError("Use an HTTPS Jira URL to protect your API token in transit.")

    try:
        response = requests.get(
            f"{jira_url}/rest/api/3/issue/{issue_key}",
            params={"fields": "*all", "expand": "names"},
            auth=(jira_email, jira_token),
            headers={"Accept": "application/json"},
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    except requests.Timeout as error:
        raise JiraError("Jira did not respond in time. Try again shortly.") from error
    except requests.RequestException as error:
        raise JiraError("Could not connect to Jira. Check the URL and try again.") from error

    if response.status_code in {401, 403}:
        raise JiraError("Jira rejected the credentials or access to this issue.")
    if response.status_code == 404:
        raise JiraError("The Jira issue was not found or is not accessible.")
    if response.status_code >= 500:
        raise JiraError("Jira is temporarily unavailable. Try again shortly.")
    if response.status_code >= 400:
        raise JiraError(f"Jira returned an error ({response.status_code}).")

    try:
        payload = response.json()
    except (ValueError, requests.JSONDecodeError) as error:
        raise JiraError("Jira returned an unreadable response.") from error

    fields = payload.get("fields") if isinstance(payload, dict) else None
    if not isinstance(fields, dict):
        raise JiraError("Jira returned issue data in an unexpected format.")

    names = payload.get("names", {})
    if not isinstance(names, dict):
        names = {}
    return {
        "key": str(payload.get("key") or issue_key),
        "summary": _to_text(fields.get("summary")),
        "description": _to_text(fields.get("description")),
        "acceptance_criteria": _acceptance_criteria(fields, names),
    }