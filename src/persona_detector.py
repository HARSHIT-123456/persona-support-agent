from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

PROMPT = """
Classify the customer into exactly one persona.

Options:
1. Technical Expert
2. Frustrated User
3. Business Executive

Message:
{message}

Return only persona name.
"""

def detect_persona(message):
    response = llm.invoke(
        PROMPT.format(message=message)
    )

    return response.content.strip()