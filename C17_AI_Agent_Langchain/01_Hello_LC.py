import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def main():
    llm= ChatGroq(model=os.getenv('LLM_MODEL'), 
                    temperature=1)
    query= input("Enter Question related to QA: ")
    response= llm.invoke(query)
    print(response)

if __name__ == "__main__":
    main()



