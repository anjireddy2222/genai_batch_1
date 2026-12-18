from langchain_openai import ChatOpenAI


def ask_openai(prompt):

    llm_client = ChatOpenAI(model="gpt-5.5", api_key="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")
    response = llm_client.invoke(prompt)

    return response


