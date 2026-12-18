
def get_final_prompt(rag_data, user_message):

    system_prompt = f"""
    You are enterprise document assistant.

    answer user's queries using only the the provided data context.
    Rules:
    1. don't invent or imagine content or response.
    2. if the answer is not availbale in data conetxt, say: no data found in the knoeledge base.
    3. give clear and concise answer

    Document context:
    {rag_data}

    User Question: 
    {user_message}
    """

    return system_prompt




