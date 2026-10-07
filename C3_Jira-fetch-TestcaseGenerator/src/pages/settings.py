import streamlit as st

from config_store import ConfigError, load_settings, save_settings


def main():
    st.set_page_config(page_title="Settings | Jira Test Case Generator", layout="wide")
    st.title("Settings")
    st.caption("Connection details are kept in local, Git-ignored settings.")

    try:
        current = load_settings()
    except ConfigError as error:
        st.error(str(error))
        return

    with st.form("settings_form"):
        jira_url = st.text_input("Jira URL", value=current["jira_url"])
        jira_email = st.text_input("Jira email", value=current["jira_email"])
        jira_token = st.text_input(
            "Jira API token",
            type="password",
            placeholder="Saved; leave blank to keep the current token"
            if current["jira_api_token"]
            else "Enter Jira API token",
        )
        clear_jira_token = st.checkbox("Clear saved Jira API token")
        provider = st.selectbox(
            "LLM provider",
            options=["ollama", "groq"],
            index=0 if current["llm_provider"] == "ollama" else 1,
            format_func=lambda value: "Ollama (local)" if value == "ollama" else "Groq",
        )
        groq_key = st.text_input(
            "Groq API key",
            type="password",
            placeholder="Saved; leave blank to keep the current key"
            if current["groq_api_key"]
            else "Enter Groq API key",
        )
        clear_groq_key = st.checkbox("Clear saved Groq API key")
        submitted = st.form_submit_button("Save settings", type="primary")

    if submitted:
        updated = {
            "jira_url": jira_url.strip(),
            "jira_email": jira_email.strip(),
            "jira_api_token": "" if clear_jira_token else jira_token or current["jira_api_token"],
            "llm_provider": provider,
            "groq_api_key": "" if clear_groq_key else groq_key or current["groq_api_key"],
        }
        try:
            save_settings(updated)
        except ConfigError as error:
            st.error(str(error))
            return
        st.session_state.pop("jira_token", None)
        st.session_state.pop("groq_key", None)
        st.success("Settings saved locally.")
        st.rerun()

    st.caption("Ollama uses http://localhost:11434 and model gemma3:1b. The model is not downloaded by this app.")
    st.caption("When Ollama is unavailable, fallback sends the Jira issue content to Groq if a key is saved.")


if __name__ == "__main__":
    main()