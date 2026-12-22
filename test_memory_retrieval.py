
from backend.long_term_memory import get_memory_context

memory_context = get_memory_context()

print("\nRetrieved Memory Context:")
print(memory_context)

assert "learning_level" in memory_context
assert "project" in memory_context

print("\nMemory retrieval test passed!")
