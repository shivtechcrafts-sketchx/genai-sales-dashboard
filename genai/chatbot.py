from .llm_provider import generate_text

def ask_question(df, question):
    sample = df.head(15).to_string()

    prompt = f"""
    You are a data analyst chatbot.

    Data sample:
    {sample}

    Question:
    {question}

    Answer in simple business terms.
    """

    return generate_text(prompt)