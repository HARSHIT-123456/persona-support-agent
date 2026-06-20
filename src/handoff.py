def create_handoff_summary(
        persona,
        query,
        history,
        docs
):

    return {
        "persona": persona,
        "issue": query,
        "conversation_history": history,
        "documents_used": docs,
        "attempted_steps": [
            "Knowledge base retrieval",
            "AI-generated response"
        ],
        "recommendation":
        "Human investigation required"
    }