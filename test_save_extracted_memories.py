
from backend.long_term_memory import (
    save_extracted_memories,
    load_memory
)

# Test new memory and updating existing memory
test_data = {
    "learning_level": "Advanced",
    "learning_language": "Python",
    "project": "AI Chatbot"
}

save_extracted_memories(test_data)

memory = load_memory()

print("\nFinal Saved Memory:")
print(memory)

assert memory["learning_level"] == "Advanced"
assert memory["learning_language"] == "Python"
assert memory["project"] == "AI Chatbot"

print("\nAutomatic memory saving test passed!")
