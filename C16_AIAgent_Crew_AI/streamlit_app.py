import os
import re
import subprocess
import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
PIPELINE = APP_DIR / "test06_task_QA_Pipeline_UI.py"
OUTPUT_FILES = {
    "Jira analysis": APP_DIR / "jira_result_analyze_results.md",
    "Test plan": APP_DIR / "testplan_test06.md",
    "Test cases": APP_DIR / "test_cases_test06.md",
    "Automation code": APP_DIR / "aut_code_test06.md",
}

st.set_page_config(page_title="Jira QA Pipeline", layout="wide")
st.title("Jira QA Pipeline")
st.write("Enter a Jira issue key to fetch and analyze the ticket.")

with st.form("jira_form"):
    issue_key = st.text_input("Jira issue key", placeholder="SCRUM-10")
    submitted = st.form_submit_button("Run QA pipeline", type="primary")

if submitted:
    issue_key = issue_key.strip().upper()

    if not re.fullmatch(r"[A-Z][A-Z0-9_]*-\d+", issue_key):
        st.error("Enter a valid issue key, for example SCRUM-10.")
    else:
        env = os.environ.copy()
        env["JIRA_ISSUE_KEY"] = issue_key

        try:
            with st.spinner(f"Running agents for {issue_key}..."):
                result = subprocess.run(
                    [sys.executable, str(PIPELINE)],
                    cwd=APP_DIR,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=900,
                    check=False,
                )
        except subprocess.TimeoutExpired:
            st.error("The pipeline exceeded 15 minutes and was stopped.")
        else:
            if result.returncode != 0:
                st.error("The pipeline failed.")
                if result.stderr:
                    st.code(result.stderr)
                if result.stdout:
                    with st.expander("Pipeline output"):
                        st.code(result.stdout)
            else:
                st.success(f"Pipeline completed for {issue_key}.")
                for title, output_path in OUTPUT_FILES.items():
                    st.subheader(title)
                    if output_path.exists():
                        st.markdown(
                            output_path.read_text(encoding="utf-8"),
                            unsafe_allow_html=False,
                        )
                    else:
                        st.warning(f"No output file was created: {output_path.name}")