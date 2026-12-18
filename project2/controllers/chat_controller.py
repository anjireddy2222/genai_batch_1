from fastapi import APIRouter
from models.chat_request import ChatRequest
from models.chat_response import ChatResponse
from services.chat_service import ChatService

chat_router = APIRouter(prefix="/chat")

chat_service = ChatService()


@chat_router.post("")
def chat_with_documents(request: ChatRequest):
    # call service layer 
    response = chat_service.chat(request) 
    
    return ChatResponse( ai_response=response, tokens_used=20 )


