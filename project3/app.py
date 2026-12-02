from fastapi import FastAPI
from controllers.chat_controller import chat_router
from controllers.auth_controller import auth_router

app = FastAPI()

app.include_router(chat_router)
app.include_router(auth_router)


@app.get("/")
def index():
    return { "message": "Sales AI server running" }




