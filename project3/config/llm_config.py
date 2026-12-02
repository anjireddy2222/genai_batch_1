from config.settings import settings
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from tools.discounts_tool import get_available_discounts
from tools.email_tool import send_email
from tools.generate_payment_link_tool import generate_payment_link
from tools.product_search_tool import search_products


class LLMClient:

    @staticmethod
    def get_llm_client(provider=None, model=None):

        provider = provider or settings.DEFAULT_LLM_PROVIDER
        llm_client = ""
        if provider.lower() == "openai":
            llm_client = ChatOpenAI(model= model or settings.DEFAULT_OPENAI_MODEL, api_key=settings.OPENAI_API_KEY)

        if provider.lower() == "anthropic":
            llm_client = ChatAnthropic(model_name= model or settings.DEFAULT_ANTHROPIC_MODEL, api_key=settings.ANTHROPIC_API_KEY)

        # return llm_client.bind_tools([ send_email, generate_payment_link, search_products])
        return llm_client

    @staticmethod
    def get_tools():
        # external mcp auth
        # get their tools
        return [ get_available_discounts, send_email, generate_payment_link, search_products ]

