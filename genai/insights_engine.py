from .llm_provider import generate_text

def generate_insights(df):
    summary = df.describe(include='all').to_string()

    prompt = f"""
    You are a senior data analyst.

    Analyze this dataset summary:

    {summary}

    Give:
    - Key business insights
    - Top performing products
    - Weak regions
    - Recommendations
    """

    return generate_text(prompt)