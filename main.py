
import os
from dotenv import load_dotenv

load_dotenv()
from src.IntentClassifier import classify, Intent
from src.agent import agent
from src.tools import (
    knowledge_base_search,
    refresh_knowledge_base
)

from fastapi import FastAPI

from src.models import (
    ChatRequest,
    ChatResponse
)

from src.chat_service import process_message

from src.exception_handler import (
    AgentException,
    agent_exception_handler,
    generic_exception_handler
)



app = FastAPI()

app.add_exception_handler(
    AgentException,
    agent_exception_handler
)

app.add_exception_handler(
    Exception,
    generic_exception_handler
)

@app.get("/health")
def health():

    return {
        "status": "UP",
        "application": "Enterprise Agentic RAG",
        "version": "1.0"
    }

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    reply = process_message(
        request.user_id,
        request.message
    )

    return ChatResponse(reply=reply)
#
#
# while True:
#
#     question = input("You: ")
#
#     if question.lower() in ["exit", "quit", "bye"]:
#         print("Goodbye!")
#         break
#
#     intent = classify(question)
#
#     print(f"\nIntent : {intent.value}")
#
#     if intent == Intent.GENERAL:
#
#         response = agent.invoke(
#             {
#                 "messages": [
#                     {
#                         "role": "user",
#                         "content": question
#                     }
#                 ]
#             },
#         config = {
#             "configurable": {
#                 "thread_id": "thread1"
#             }
#         }
#         )
#
#     elif intent == Intent.DOCUMENT:
#
#         response = knowledge_base_search.invoke(
#             {"query": question}
#         )
#
#         print("\nAssistant:")
#         print(response)
#         continue
#
#     elif intent == Intent.ADMIN:
#
#         response = refresh_knowledge_base.invoke(
#             {}
#         )
#
#         print("\nAssistant:")
#         print(response)
#         continue
#
#     print("\nAssistant:")
#
#     for msg in reversed(response["messages"]):
#         if hasattr(msg, "content") and msg.content:
#             print(msg.content)
#             break