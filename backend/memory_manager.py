
def get_recent_messages(messages, limit=5):
    """
    Return only the latest messages.

    messages: Complete conversation history
    limit: Maximum number of recent messages
    """

    if limit <= 0:
        return []

    return messages[-limit:]


def summarize_conversation(messages, llm):
    """
    Summarize the conversation using an LLM.
    """

    if not messages:
        return ""

    conversation = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in messages
    )

    prompt = f"""
    Summarize the following conversation.

    Keep:
    1. Important topics discussed.
    2. Important information shared.
    3. The user's learning progress or preferences,
       if clearly mentioned.

    Do not invent information.

    Conversation:
    {conversation}

    Short Summary:
    """

    response = llm.invoke(prompt)

    return response.content.strip()

