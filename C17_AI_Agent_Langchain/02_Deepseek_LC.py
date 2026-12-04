import os

from langchain_deepseek import ChatDeepSeek
from dotenv import load_dotenv

load_dotenv()

llm = ChatDeepSeek(
        model="deepseek-chat",
        temperature=0,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    # other params...
    )
messages = [
    (
        "system",
        "You are a helpful coding agent.",
    ),
    ("human", 
    "I love programming."),
    ]


ai_msg = llm.invoke(messages)
ai_msg.content
