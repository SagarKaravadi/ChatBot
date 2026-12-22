
import json
from pathlib import Path

MEMORY_FILE = Path("long_term_memory.json")


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)

    print("Memory saved successfully!")


def load_memory():
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        memory = json.load(file)

    print("Memory loaded successfully!")
    return memory


def add_memory(key, value):
    memory = load_memory()

    if key in memory:
        print("Memory already exists!")
        return

    memory[key] = value
    save_memory(memory)
    print("New memory added!")


def update_memory(key, value):
    memory = load_memory()

    if key not in memory:
        print("Memory not found!")
        return

    memory[key] = value
    save_memory(memory)
    print("Memory updated!")


def delete_memory(key):
    memory = load_memory()

    if key not in memory:
        print("Memory not found!")
        return

    del memory[key]
    save_memory(memory)
    print("Memory deleted!")

def get_memory_context():
    """
    Retrieve saved memories and convert them into chatbot context.
    """

    memory = load_memory()

    if not memory:
        return "No saved memories available."

    memory_context = "User's Saved Information:\n"

    for key, value in memory.items():
        memory_context += f"{key}: {value}\n"

    return memory_context
