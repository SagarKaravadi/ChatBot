
from backend.long_term_memory import extract_memories
from chatbot import get_ai_client

llm = get_ai_client()

conversation = """
I am learning Python.
My learning level is Intermediate.
I am building an AI Chatbot.
I prefer simple explanations.
"""

memories = extract_memories(conversation, llm)

print("\nExtracted Memories:")
print(memories)

assert isinstance(memories, dict)

print("\nMemory extraction test passed!")

def save_extracted_memories(extracted_memories):
    """
    Add new memories or update existing memories.
    """

    if not isinstance(extracted_memories, dict):
        print("Invalid memory data.")
        return

    memory = load_memory()

    for key, value in extracted_memories.items():

        if not key or not isinstance(value, str):
            continue

        if not value.strip():
            continue

        if key in memory:
            memory[key] = value
            print(f"Updated memory: {key}")

        else:
            memory[key] = value
            print(f"Added memory: {key}")

    save_memory(memory)

    print("Extracted memories saved successfully!")
