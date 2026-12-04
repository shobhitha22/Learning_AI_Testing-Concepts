import os

from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

def main():
    agent=create_agent(model=os.environ.get("DEEPSEEK_MODEL"))
    query=input("Enter your query: ")
    result = agent.invoke({"messages": [("user", query)]})
    print(result["messages"][-1].text)

if __name__ == "__main__":
    main()