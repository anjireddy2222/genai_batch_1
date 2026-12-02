from models.support_msg_request import SupportMsgRequest
from config.llm_config import AiAgent
from prompts.support_prompt import support_prompt
import json

class SupportService:

    def handle_support_chat(self, req: SupportMsgRequest, messages):
        ai_agent = AiAgent.get_ai_agent( prompt=support_prompt )
        print(messages)
        messages.append({ "role": "user", "content": req.user_message })
        print(messages)
        ai_response = ai_agent.invoke({ "messages":  messages})
        ai_json_data = json.loads( ai_response["messages"][-1].content )

        

        return ai_json_data
