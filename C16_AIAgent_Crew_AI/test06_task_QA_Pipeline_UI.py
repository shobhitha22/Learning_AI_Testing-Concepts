# complete QA Pipeline Agent
# where we fetch and analyze the JIRA ticket from the JIRA. 
#Prepare the test plan accordingly. 
#then prepare the test cases and then 
#write the automation scripts either using selenium or playwright


#Agent1 : jira_analyzer
#Agent2: testplan_creator
#Agent3: testcase_writer
#Agent4: automation_coder



import os
import requests
import json

from crewai import Agent, Crew, LLM, Task, Process
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
# step1 - set up the brain (LLM) for the agent  
load_dotenv(env_path)

groq_llm = LLM(
    model=f"groq/{os.getenv('GROQ_MODEL')}",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE_URL"),
    max_tokens=1200,
)

deepseek_llm = LLM(
    model=f"deepseek/{os.getenv('DEEPSEEK_MODEL')}",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
    max_tokens=1500,
)

def fetch_jira_api(issue_key="SCRUM-10"):
    jira_url = os.getenv("JIRA_BASE_URL", "").strip().rstrip("/")
    jira_email = os.getenv("JIRA_EMAIL", "").strip()
    jira_api_token = os.getenv("JIRA_API_TOKEN", "").strip()

    if not jira_url or not jira_email or not jira_api_token:
        raise RuntimeError(
            "Set JIRA_BASE_URL, JIRA_EMAIL, and JIRA_API_TOKEN in .env"
        )

    response = requests.get(
        f"{jira_url}/rest/api/3/issue/{issue_key}",
        params={"fields": "summary,description,issuetype,status,priority"},
        auth=(jira_email, jira_api_token),
        headers={"Accept": "application/json"},
        timeout=20,
    )
    response.raise_for_status()

    payload = response.json()
    fields = payload["fields"]

    return {
        "key": payload["key"],
        "summary": fields.get("summary", ""),
        "issue_type": fields["issuetype"]["name"],
        "status": fields["status"]["name"],
        "priority": (
            fields["priority"]["name"]
            if fields.get("priority") else "Not specified"
        ),
        "description": fields.get("description", ""),
    }



jira_analyzer_agent = Agent(
    role="Senior QA Analyst",
    goal=(
        "Analyze Jira tickets and identify testable requirements, including "
        "functional and non-functional requirements, acceptance criteria, "
        "UI/API behavior, boundary conditions, and edge cases."
    ),
    backstory=(
        "You are an experienced QA analyst who translates Jira ticket details "
        "into clear, testable requirements. Do not invent details; identify "
        "missing information and assumptions explicitly."
    ),
    llm=groq_llm,
    verbose=True,
)
issue_key = os.getenv("JIRA_ISSUE_KEY", "SCRUM-10")
jira_data = json.dumps(fetch_jira_api(issue_key), indent=2)


jira_result_task = Task(
    description=f"""
        Analyze the Jira ticket data below. Extract:
        - Ticket key, summary, and overview
        - Business purpose
        - Functional and non-functional requirements, when present
        - Acceptance criteria
        - Repro steps and observed result, if present
        - Testable UI/API requirements, boundary cases, and edge cases
        - Missing information, assumptions, and questions for the requester

        Do not invent details that are absent from the ticket. Label missing details clearly.

        Jira ticket data:
        {jira_data}
        """,
    expected_output=(
        "A concise Markdown analysis containing: overview, functional requirements, "
        "non-functional requirements, acceptance criteria, testable scenarios, "
        "edge cases, and missing information."
        ),
    agent=jira_analyzer_agent,
    output_file=str(
        Path(__file__).resolve().parent / "jira_result_analyze_results.md"
    ),
)



test_plan_create_agent = Agent(
    role="Senior QA Test Lead and Test Plan Architect",
    goal=(
        "Create a clear, practical test plan based on the requirements "
        "identified by the Jira Analyzer agent."
    ),
    backstory=(
        "You are an experienced QA test lead who develops detailed test "
        "plans. You use the provided requirements to define prerequisites, "
        "test environments, approach, and other relevant planning details. "
        "Clearly identify information that is missing rather than inventing it."
    ),
    llm=deepseek_llm,
    verbose=True,
)

testPlan_task = Task(
    description="""Using the requirements from the Jira analysis, prepare a
                complete test plan containing all 13 sections below:

                1. Objective
                2. Scope (In-Scope & Out-of-Scope)
                3. Test Strategy & Approach
                4. Test Environments & Test Data
                5. Roles & Responsibilities
                6. Entry Criteria
                7. Exit Criteria
                8. Test types and coverage
                9. Test Deliverables
                10. Test Schedule & Milestones
                11. Tools & Automation Framework (use selenium with python for E2E automation)
                12. Risks, Assumptions & Mitigations
                13. Defect Management and closure

                Do not invent project-specific details. Mark unavailable information as TBD.""",
    expected_output=(
        "A Markdown test plan of no more than 600 words containing the 13 "
        "requested sections. Mark unavailable information as TBD."
    ),
    agent=test_plan_create_agent,
    context=[jira_result_task],
    output_file=str(
        Path(__file__).resolve().parent / "testplan_test06.md"
    ),
)



testcase_create_agent = Agent(
    role="Senior QA Test Engineer",
    goal=(
        "Create clear, traceable test cases from the test plan and Jira "
        "requirements, covering relevant positive, negative, boundary, "
        "and edge-case scenarios."
    ),
    backstory=(
        "You are an experienced QA engineer who writes concise, reproducible "
        "test cases. Do not invent requirements or test data. Identify "
        "assumptions or missing information explicitly."
    ),
    llm=groq_llm,
    verbose=True,
)

testcase_create_task = Task(
    description=(
        "Create 5-7  test cases using the provided test plan and Jira "
        "analysis. Cover relevant positive, negative, boundary-value, and "
        "edge-case scenarios. Return them as a Markdown table with exactly "
        "these columns: Test Case ID, Requirement / Acceptance Criteria ID, "
        "Scenario / Title, Test Type / Priority, Preconditions / Test Data, "
        "Steps, Expected Result, Actual Result, Status, Defect ID / Comments. "
        "Do not invent requirements or claim that tests have been executed. "
        "For every new test case, set Actual Result to null and Status to "
        "'Not Run'. Use 'N/A' for a Defect ID when none exists."
    ),
    expected_output=(
        "A Markdown table containing 5–7 test cases and no more than 10 columns."
    ),
    agent=testcase_create_agent,
    context=[testPlan_task, jira_result_task],
    output_file=str(
        Path(__file__).resolve().parent / "test_cases_test06.md"
    ),
)



automation_code_create_agent= Agent(
    role=" You are a senior SDET Tester",
    goal=" Write automation code in selenium according to the test cases given by the "
        "test case create agent",
    backstory=" You are a senior SDET Tester who can write the automation code"
    "by seeing the manual test cases from test_case_create_agent generated in selenium ",
    llm=deepseek_llm,
    verbose=True
) 

aut_code_task= Task(
    description=" You are a senior SDET Automation tester",
   expected_output=(
        "A concise Selenium Python example for 2 P0/P1 test cases. Include setup, "
        "locators, actions, assertions, and teardown."
    ), 
    agent=automation_code_create_agent,
    context=[testcase_create_task, testPlan_task, jira_result_task],
    output_file=str(
        Path(__file__).resolve().parent / "aut_code_test06.md"
    ),
)


crew= Crew(
    agents=[jira_analyzer_agent, test_plan_create_agent, testcase_create_agent, automation_code_create_agent],
    tasks=[jira_result_task, testPlan_task, testcase_create_task ,aut_code_task],
    verbose=True,
    process=Process.sequential
)


if __name__ == "__main__":
    result=crew.kickoff()
    print(result)







