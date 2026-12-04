# QA Research Analyst
# QA Documentation Writer


from crewai import LLM, Agent, Task, Crew, Process
from dotenv import load_dotenv

import os

load_dotenv()

groqllm= LLM(
    model=f"groq/{os.getenv('GROQ_MODEL')}",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=os.getenv("GROQ_BASE-URL")
)


research_agent = Agent(
    role="QA Research Analyst",
    goal="Find the bugs in the application",
    backstory="you are a QA Reasearcher Who identified a lot of the bugs in the testing web apps" 
    "and specialize in identifying patterns and trends in software defects.",
    llm=groqllm,
    verbose=True
)

research_task = Task(
    description=""" Research and list the top 5 most common bug 
    categories in modern web applications. For each category, 
    provide: name, frequency (percentage), example, and impact level.""",
    expected_output="""A ranked list of 5 bug categories with 
    name, frequency, example, and impact for each.""",
    agent=research_agent
)

writer_Agent = Agent(
    role="QA Documentation writer",
    goal="Create clear, actionable bug prevention guidelines",
    backstory="""You are a technical writer specializing in QA 
    documentation. You turn complex bug data into simple, 
    actionable checklists that developers can follow.""",
    llm=groqllm,
    verbose=True
)

writer_task = Task(
    description="""Based on the research provided, create a 
    'Bug Prevention Checklist' that developers can use before 
    submitting a pull request. Make it practical and actionable.""",
    expected_output="""A formatted checklist with 5-10 items 
    that developers can quickly review before code submission.""",
    agent=writer_Agent,
    context= [research_agent]
)

crew= Crew(
    agents=[research_agent,writer_Agent],
    tasks=[research_task,writer_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    result- crew.kickoff()
    print(result)




