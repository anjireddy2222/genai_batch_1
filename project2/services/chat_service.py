from models.chat_request import ChatRequest
from services.rag_service import get_vecotr_db
from services.prompt_service import get_final_prompt
from services.openai_client import ask_openai
from services.pinecone_service import get_pincon_store

class ChatService: 

    # receive user message from controller -> function/method
    # vecor db connection -- rag_service
    # get data from vector db
    # create prompt -> prompt_service
    # send data to llm -> llm service

    def chat(self, request: ChatRequest):
        print("chat service called" + request.user_message)

        # vector_db = get_vecotr_db()
        vector_db = get_pincon_store()

        relevant_docs = vector_db.similarity_search( query= request.user_message, k=3 )
        # print( relevant_docs )

        if not relevant_docs:
            return "No matching data found in company knowledge base"

        rag_data = []
        for doc in relevant_docs:
            rag_data.append(doc.page_content)

        print( rag_data )

        final_prompt = get_final_prompt(rag_data, request.user_message)


        response = ask_openai(final_prompt)

        return response.content





        

