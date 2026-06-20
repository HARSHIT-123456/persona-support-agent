ESCALATION_KEYWORDS = [

    "billing",
    "refund",
    "lawsuit",
    "legal",
    "account hacked",
    "payment dispute"
]

def should_escalate(
        query,
        similarity_score,
        failed_attempts
):

    if similarity_score > 1.3:
        return True

    if failed_attempts >= 2:
        return True

    if any(
        word in query.lower()
        for word in ESCALATION_KEYWORDS
    ):
        return True

    return False