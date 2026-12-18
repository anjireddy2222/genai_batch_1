from fastapi import APIRouter
from models.file_response import FileResponse
from fastapi import UploadFile, File
from services.file_service import FileService

file_router = APIRouter(prefix="/files")
file_service = FileService()


@file_router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    print(file)
    docuemnts = await file_service.upload_files_with_pinecone(file)
    # call service code
    return FileResponse( message="file uploaded successfully", file_name="fasfhgasfhja75612875182125.pdf" )



@file_router.post("/delete")
def delete_file():
    return { "message": "delete file response"}


@file_router.get("/list")
def get_files():
    return { "message": "uploaded files list" }


