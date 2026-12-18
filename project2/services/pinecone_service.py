from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings

pinecone = Pinecone( api_key="pcsk_4BpzPp_2DVW9BUfqwxjjsqzVM1GoCDDGmZ1rTCstzhKrLEwpyiN3j42afK63WgeMvUaCv4")

index = pinecone.Index("enterprise-rag")

embeddings = OpenAIEmbeddings(api_key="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", model="text-embedding-3-small")


def get_pincon_store():
    vector_db = PineconeVectorStore( index=index, embedding = embeddings)
    return vector_db




