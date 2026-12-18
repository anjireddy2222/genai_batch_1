from pydantic import BaseModel


class ChatResponse(BaseModel):
    ai_response: str
    tokens_used: int



