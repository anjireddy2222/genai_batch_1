from fastapi import APIRouter
from fastapi import HTTPException
from config.settings import settings
from config.llm_config import LLMClient
from models.chat_request_model import ChatRequestModel
from models.chat_response_model import ChatResponseModel
from services.chat_serrvice import ChatService


chat_router = APIRouter(prefix="/chat")
chat_service = ChatService()

@chat_router.post("")
def sales_chat(req: ChatRequestModel):
    ai_reply = chat_service.ai_chat(req)
    return ai_reply
    # return ChatResponseModel(ai_reply=ai_reply)

