import json
from pathlib import Path

# Location of the memory file
MEMORY_FILE = Path("long_term_memory.json")


def save_memory(memory):
    """
    Save important information into a JSON file.
    """

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            memory,
            file,
            indent=4
        )

    print("Memory saved successfully!")


def load_memory():
    """
    Load previously saved information.
    """

    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:

        memory = json.load(file)

    print("Memory loaded successfully!")

    return memory


def add_memory(key, value):
    """Add a new key-value pair if the key does not already exist."""
    memory = load_memory()

    if key in memory:
        print("Memory already exists!")
        return

    memory[key] = value
    save_memory(memory)
    print("New memory added!")


def update_memory(key, value):
    """Update an existing key-value pair."""
    memory = load_memory()

    if key not in memory:
        print("Memory not found!")
        return

    memory[key] = value
    save_memory(memory)
    print("Memory updated!")


def delete_memory(key):
    """Delete an existing key from memory."""
    memory = load_memory()

    if key not in memory:
        print("Memory not found!")
        return

    del memory[key]
    save_memory(memory)
    print("Memory deleted!")


def get_memory_context():
    """Retrieve saved memories and convert them into chatbot context."""
    memory = load_memory()

    if not memory:
        return "No saved memories available."

    memory_context = "User's Saved Information:\n"

    for key, value in memory.items():
        memory_context += f"{key}: {value}\n"

    return memory_context
def extract_memories(conversation, llm):
    """
    Extract useful user information from a conversation.
    """

    prompt = f"""
You are a memory extraction assistant.

Extract only facts explicitly stated by the user.

Identify:
- learning_language
- learning_level
- project
- preferences

Return only valid JSON.
Do not invent missing information.
Use an empty JSON object if no useful information exists.

Conversation:
{conversation}
"""

    response = llm.invoke(prompt)

    try:
        memories = json.loads(response.content)

        if not isinstance(memories, dict):
            return {}

        return memories

    except (json.JSONDecodeError, TypeError):
        print("Invalid JSON received from LLM.")
        return {}




def get_relevant_memories(question):
    """
    Retrieve only memories relevant to the question.
    """

    memory = load_memory()

    if not memory:
        return {}

    question = question.lower()

    relevant_memory = {}

    for key, value in memory.items():

        if key.lower() in question:
            relevant_memory[key] = value

        elif any(word in question for word in key.lower().split("_")):
            relevant_memory[key] = value

    return relevant_memory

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
