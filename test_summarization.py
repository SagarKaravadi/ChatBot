
from backend.memory_manager import summarize_conversation
from chatbot import get_ai_client

messages = [
    {"role": "user", "content": "What is Python?"},
    {
        "role": "assistant",
        "content": "Python is a programming language."
    },
    {"role": "user", "content": "What are variables?"},
    {
        "role": "assistant",
        "content": "Variables store values."
    },
    {"role": "user", "content": "What are lists?"},
    {
        "role": "assistant",
        "content": "Lists store multiple values."
    }
]

llm = get_ai_client()

summary = summarize_conversation(messages, llm)

print("\n========== CONVERSATION SUMMARY ==========")
print(summary)

assert isinstance(summary, str)
assert len(summary.strip()) > 0

print("\nSummarization test passed!")
