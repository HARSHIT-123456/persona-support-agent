from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

def generate_response(
    persona,
    query,
    context
):

    styles = {

        "Technical Expert":
        """
        Be highly technical.
        Include root cause analysis.
        Include troubleshooting steps.
        """,

        "Frustrated User":
        """
        Be empathetic.
        Use simple language.
        Reassure the user.
        """,

        "Business Executive":
        """
        Be concise.
        Explain business impact.
        Avoid technical jargon.
        """
    }

    prompt = f"""
    You are customer support.

    Persona:
    {persona}

    Style:
    {styles[persona]}

    Context:
    {context}

    Question:
    {query}

    Only answer from context.
    If answer unavailable say:
    "Information not available."
    """

    return llm.invoke(prompt).content