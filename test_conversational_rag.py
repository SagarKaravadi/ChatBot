
from backend.rag_pipeline import (
    load_or_create_knowledge_base,
    generate_rag_answer
)

from backend.chat_history import ChatHistory
from chatbot import get_ai_client


# Step 1: Load saved knowledge base
index, chunks = load_or_create_knowledge_base("documents")

# Step 2: Create chat history
history = ChatHistory()

# Step 3: Load LLM
llm = get_ai_client()


# First conversation
question1 = "What are the four principles of OOP?"

history.add_user_message(question1)

answer1 = generate_rag_answer(
    question1,
    index,
    chunks,
    llm,
    chat_history=history
)

history.add_assistant_message(answer1)

print("\nFirst Answer:")
print(answer1)


# Follow-up conversation
question2 = "Explain the first principle with an example."

history.add_user_message(question2)

answer2 = generate_rag_answer(
    question2,
    index,
    chunks,
    llm,
    chat_history=history
)

history.add_assistant_message(answer2)

print("\nFollow-up Answer:")
print(answer2)


# Display complete conversation
print("\nComplete Chat History:")
for message in history.get_history():
    print(message)
