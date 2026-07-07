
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
from src.Policy import get_policies

from src.memory import conversation_memory

from src.models import (
    ChatRequest,
    ChatResponse, PolicyResponse, PolicySelectionRequest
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
@app.get(
    "/policies",
    response_model=PolicyResponse
)
def policies():
    return get_policies()


@app.post("/selectPolicy")
def select_policy(request: PolicySelectionRequest):

    conversation_memory[request.policy_id] = {
        "policy": request.policy_id,
        "history": []

    }
    print(conversation_memory)

    return {
        "status": "Success",
        "message": f"Policy '{request.policy_id}' selected successfully."
    }

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    # session = conversation_memory.get(request.policy_id)
    #
    # if session is None:
    #     return ChatResponse(
    #         reply="Please select a policy first."
    #     )
    #
    selected_policy = request.policy_id

    #selected_policy = conversation_memory.get(request.user_id, {}).get("policy")
    print("Selected policy", selected_policy)

    if selected_policy:
        question = f"{selected_policy} {request.message}"
    else:
        question = request.message
    print("Question", question)
    conversation_memory[request.user_id] = {}
    reply = process_message(
        request.user_id,
        question
    )

    return ChatResponse(reply=reply)
