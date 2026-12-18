from fastapi import UploadFile, HTTPException
import os
import uuid
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from services.embed_service import get_embed_function
from services.pinecone_service import get_pincon_store

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = [ ".pdf", ".txt", ".docx", ".doc"  ]

class FileService:

    async def upload_file(self, file_data: UploadFile):
        print(  )
        file_extension = os.path.splitext(file_data.filename)[1].lower()
        # if file_extension in ALLOWED_EXTENSIONS:
        #     print("file allowed")
        # else:
        #     print("file not allowed")

        if file_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException( status_code=400, detail="Only pdf, doc, docx and txt files are allowed"  )

        unique_file_name = f"{uuid.uuid4()}{file_extension}"
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        # print("before saving")
        file_final_path = os.path.join( UPLOAD_FOLDER, unique_file_name )
        with open( file_final_path, "wb" ) as f:
            # print("saving 1")
            f.write(await file_data.read())
        # print("end")

        if file_extension == ".pdf":
            loader = PyPDFLoader(file_final_path)
        elif file_extension == ".docx":
            loader = Docx2txtLoader(file_final_path)
        else:
            loader = TextLoader(file_final_path)

        documents = loader.load()
        print(documents)

        splitter = RecursiveCharacterTextSplitter( chunk_size=400, chunk_overlap=100 )

        chunks = splitter.split_documents(documents)

        print( len(chunks) )

        
        embeddings = get_embed_function()
        chroma_db = Chroma( persist_directory="chromadb", collection_name="chat_with_files_db", embedding_function=embeddings )
        chroma_db.add_documents( chunks )

        return documents


    async def upload_files_with_pinecone(self, file_data: UploadFile):
        print(  )
        file_extension = os.path.splitext(file_data.filename)[1].lower()
        # if file_extension in ALLOWED_EXTENSIONS:
        #     print("file allowed")
        # else:
        #     print("file not allowed")

        if file_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException( status_code=400, detail="Only pdf, doc, docx and txt files are allowed"  )

        unique_file_name = f"{uuid.uuid4()}{file_extension}"
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        # print("before saving")
        file_final_path = os.path.join( UPLOAD_FOLDER, unique_file_name )
        with open( file_final_path, "wb" ) as f:
            # print("saving 1")
            f.write(await file_data.read())
        # print("end")

        if file_extension == ".pdf":
            loader = PyPDFLoader(file_final_path)
        elif file_extension == ".docx":
            loader = Docx2txtLoader(file_final_path)
        else:
            loader = TextLoader(file_final_path)

        documents = loader.load()
        print(documents)

        splitter = RecursiveCharacterTextSplitter( chunk_size=400, chunk_overlap=100 )

        chunks = splitter.split_documents(documents)

        print( len(chunks) )

        
        # embeddings = get_embed_function()
        # chroma_db = Chroma( persist_directory="chromadb", collection_name="chat_with_files_db", embedding_function=embeddings )
        # chroma_db.add_documents( chunks )

        pinecone_db = get_pincon_store()
        pinecone_db.add_documents( chunks )

        return documents





        
# aws s3 -> bucket, file path -> uploads/1.pdf , secret keys

# abcdefghijklmnop

# chunk_size = 10
# overlap= 0

# c1 = abcdefghijk
# c2 = lmnop



