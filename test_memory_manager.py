
from backend.memory_manager import get_recent_messages

messages = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi"},
    {"role": "user", "content": "What is Python?"},
    {"role": "assistant", "content": "Python is a language."},
    {"role": "user", "content": "Explain variables"}
]

recent = get_recent_messages(messages, limit=2)

print("Recent Messages:")
print(recent)

assert len(recent) == 2
assert recent[-1]["content"] == "Explain variables"
assert len(messages) == 5

print("Memory manager test passed!")
