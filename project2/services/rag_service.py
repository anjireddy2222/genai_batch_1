
from langchain_chroma import Chroma
from services.embed_service import get_embed_function

CHROMA_DB_APTH = "chromadb"
COLLECTION_NAME = "chat_with_files_db"

def get_vecotr_db():
    embeddings = get_embed_function()
    vector_db = Chroma( collection_name=COLLECTION_NAME, persist_directory=CHROMA_DB_APTH, embedding_function= embeddings)
    return vector_db







