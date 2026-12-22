
from backend.long_term_memory import (
    save_memory,
    load_memory,
    add_memory,
    update_memory,
    delete_memory
)

# Start with sample memory
save_memory({
    "learning_level": "Beginner",
    "learning_topic": "Python"
})

# 1. Add a new memory
add_memory("project", "AI Chatbot")

# 2. Update existing memory
update_memory("learning_level", "Intermediate")

# 3. Delete existing memory
delete_memory("learning_topic")

# 4. Display final memory
final_memory = load_memory()

print("\nFinal Memory:")
print(final_memory)

# Verify all operations
assert final_memory["learning_level"] == "Intermediate"
assert final_memory["project"] == "AI Chatbot"
assert "learning_topic" not in final_memory

print("\nMemory operations test passed!")
