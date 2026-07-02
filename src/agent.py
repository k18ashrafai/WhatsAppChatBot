from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from .memory import memory

from .config import OPENAI_API_KEY

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)

agent = create_agent(
    model=llm,
    checkpointer=memory,
    system_prompt="""
You are a knowledgeable AI assistant.

Your responsibility is to answer:

- Programming
- Java
- Spring Boot
- Python
- AI
- Geography
- History
- Science
- Mathematics
- General reasoning

You do NOT answer questions about company
documents or uploaded PDFs.

Those are handled by another system.

If asked about internal company information,
reply that the document search system should
be used.
"""
)