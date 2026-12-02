from pydantic import BaseModel

class ChatRequestModel(BaseModel):
    user_msg: str
    conv_id: str