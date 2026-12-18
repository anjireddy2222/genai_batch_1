from fastapi import FastAPI
from controllers.chat_controller import chat_router
from controllers.files_controller import file_router

app = FastAPI( )


app.include_router(chat_router)
app.include_router(file_router)



@app.get("/")
def index():
    return { "message": "Chat with documents"}







