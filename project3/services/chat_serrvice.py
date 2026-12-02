from models.chat_request_model import ChatRequestModel
from config.llm_config import LLMClient
from prompts.sales_ai_prompt import ai_prompt
import json 
from tools.product_search_tool import search_products
import pymysql
from langchain.agents import create_agent


class ChatService:

    def connect_to_db(self): # Connect to the database xyz.rds.aws.com
        return pymysql.connect(host="localhost", user="root", password="15081947", database="genai_b1_p3_db", cursorclass=pymysql.cursors.DictCursor)

    def ai_chat(self, req: ChatRequestModel):
        print("inside service class: " + req.user_msg)
        # get conversation history
        sql_query = "select * from conv_messages where conv_id=%s"
        connection = self.connect_to_db()
        cursor = connection.cursor()
        cursor.execute(sql_query, (req.conv_id))
        db_messages = cursor.fetchall()
        conv_history = ""
        messages = []
        for msg in db_messages:
            conv_history = conv_history + f"user_type: {msg["message_from"]} and user_message: {msg["message"]}\n"
            message = { "role": msg["message_from"] , "content": msg["message"] }
            messages.append(message)

        conv_history = conv_history + f"user input: {req.user_msg}\n"
        messages.append( { "role": "user", "content": req.user_msg } )

        # return conv_history
        llm_client = LLMClient.get_llm_client()
        prompt = ai_prompt
        prompt = f"{prompt} \n {conv_history}"
        # print(prompt)
        
        sales_agent = create_agent( model=llm_client, system_prompt=prompt, tools= LLMClient.get_tools() )
        ai_response = sales_agent.invoke({ "messages": messages })
        ai_response = ai_response["messages"][-1].content
        ai_response = json.loads(ai_response)

        insert_query = "insert into conv_messages(conv_id, message, message_from) values(%s, %s, %s)"
        cursor.execute(insert_query, (req.conv_id, req.user_msg, "user" ))

        insert_query = "insert into conv_messages(conv_id, message, message_from) values(%s, %s, %s)"
        cursor.execute(insert_query, (req.conv_id, ai_response["message"], "assistant" ))

        connection.commit()
        connection.close()
        
        return { "ai_response" : ai_response  }
