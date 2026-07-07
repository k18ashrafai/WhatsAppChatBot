from pydantic import BaseModel


class ChatRequest(BaseModel):
    user_id: str
    message: str
    policy_id:str


class ChatResponse(BaseModel):
    reply: str


class Policy(BaseModel):
    id: str
    name: str

class PolicyResponse(BaseModel):
    policies: list[Policy]

class PolicySelectionRequest(BaseModel):
    user_id: str
    policy_id: str