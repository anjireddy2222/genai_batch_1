from pydantic import BaseModel

class ChatResponseModel(BaseModel):
    ai_reply: dict

