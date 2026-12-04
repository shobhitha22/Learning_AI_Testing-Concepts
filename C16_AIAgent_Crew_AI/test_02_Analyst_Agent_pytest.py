# Test Ananlyst Agent
#
# A senior QA with 15 years (JIRA MD)
# of experience. 
# Based on the feature,(JIRA - VWO-140) 
# it will jus t analyze the requirement
# and suggest a 5-10 testcases(p0 testcases).

import os
import pytest

from crewai import Agent, Crew, LLM, Task
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
# step1 - set up the brain (LLM) for the agent
load_dotenv(env_path)

groq_llm = LLM(
    # model=f"openai/{os.getenv('GROQ_MODEL')}",
    model=f"groq/{os.getenv('GROQ_MODEL')}",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE-URL")
)

# step2 - create the agent

qa_agent = Agent(
    role="Senior QA Engineer",
    goal="Analyze the feature requirements and suggest test cases",
    backstory="A senior QA with 15 years of experience in test planning and test analysis.",
    llm=groq_llm,
    verbose=True
)

#step3- create the task for the agent
test_case_create = Task(
    description="create 5-10 test cases for the given feature",
    expected_output="A numbered List of 5-10 test cases with brief descriptions for a app.vwo.com Login page with the username, password and submit button with remember me functionality",
    agent=qa_agent
)

#step4 - Add to crew

crew = Crew(
    agents=[qa_agent], 
    tasks=[test_case_create], 
    verbose=True
    )

@pytest.mark.agent
def test_runcrewAgent():
    result=crew.kickoff()
    print(result)


