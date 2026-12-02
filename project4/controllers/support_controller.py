from fastapi import APIRouter, Depends
from models.support_msg_request import SupportMsgRequest
from services.support_service import SupportService
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Annotated
from models.conv_messages_dto import ConvMessages

from config.db_config import DbConfig

support_router = APIRouter()
support_service = SupportService()


@support_router.post("/support/msg")
def support_msg(
    req: SupportMsgRequest,
    db: Annotated[Session, Depends(DbConfig.get_db)],
):
    
    print("Request received:", req)
    query = select(ConvMessages).where(
        ConvMessages.user_id == req.user_id
    )
    messages = db.scalars(query).all()
    # print( messages )
    history = []
    for msg in messages:
        history.append( {"role": msg.message_from, "content": msg.message } )
    ai_response = support_service.handle_support_chat(req, history)


    return { "status": "success", "message": "chat api endpoint", "data": ai_response }





