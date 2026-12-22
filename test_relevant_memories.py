
from backend.long_term_memory import get_relevant_memories

question = "What is my learning level?"

memories = get_relevant_memories(question)

print("\nRelevant Memories:")
print(memories)

assert "learning_level" in memories
assert memories["learning_level"] == "Advanced"

print("\nRelevant memory test passed!")
