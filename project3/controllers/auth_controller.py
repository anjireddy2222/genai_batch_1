from fastapi import APIRouter


auth_router = APIRouter(prefix="/auth")


@auth_router.post("/login")
def login():
    return { "message": "login api" }


@auth_router.post("/signup")
def signup():
    return { "message": "signup api" }


@auth_router.post("/reset-password")
def reset_password():
    return { "message": "reset password api" }

