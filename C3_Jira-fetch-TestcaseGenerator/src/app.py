from pathlib import Path

import streamlit as st

from config_store import ConfigError, load_settings
from jira_client import JiraError, fetch_issue, parse_issue_key
from llm_client import LLMError, build_prompt, generate_test_cases


TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "templates" / "Testcase Creator.md"


def load_template():
    try:
        template = TEMPLATE_PATH.read_text(encoding="utf-8").strip()
    except OSError as error:
        raise ValueError("The test-case template could not be read.") from error
    if not template:
        raise ValueError("The test-case template is empty. Add content to the template file.")
    return template


def generate_for_request(message):
    issue_key = parse_issue_key(message)
    settings = load_settings()
    issue = fetch_issue(settings, issue_key)
    prompt = build_prompt(issue, load_template())
    return generate_test_cases(settings, prompt)


def main():
    st.set_page_config(page_title="Jira Test Case Generator", layout="wide")
    st.title("Jira Test Case Generator")
    st.caption("Draft test cases from a Jira issue")
    st.page_link("pages/settings.py", label="Settings")

    try:
        settings = load_settings()
        if not settings["jira_url"] or not settings["jira_email"] or not settings["jira_api_token"]:
            st.info("Add your Jira URL, email, and API token in Settings to get started.")
        elif settings["llm_provider"] == "groq" and not settings["groq_api_key"]:
            st.info("Add a Groq API key in Settings or select Ollama.")
    except ConfigError as error:
        st.error(str(error))

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    with st.form("chat_form", clear_on_submit=True):
        prompt = st.text_input("Request", placeholder="Create test cases for QA-102")
        submitted = st.form_submit_button("Send", type="primary")

    if submitted:
        if not prompt.strip():
            st.warning("Enter a request with one Jira issue key.")
            return
        st.session_state.messages.append({"role": "user", "content": prompt.strip()})
        try:
            with st.spinner("Fetching Jira details and generating test cases..."):
                answer = generate_for_request(prompt.strip())
        except (JiraError, LLMError, ConfigError, ValueError) as error:
            answer = f"Unable to generate test cases: {error}"
        except Exception:
            answer = "Unable to complete the request because of an unexpected application error."
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()


if __name__ == "__main__":
    main()