
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.rag_pipeline import (
    create_knowledge_base,
    generate_rag_answer
)

# STEP 1: Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

if not api_key or not model_name:
    raise ValueError("Check your Groq API configuration!")

# STEP 2: Create Groq LLM
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=300,
    timeout=30,
    api_key=api_key
)

# STEP 3: Create knowledge base
index, chunks = create_knowledge_base(
    "documents/ML_Notes.txt"
)

print("========== KNOWLEDGE BASE ==========")
print("Total chunks:", len(chunks))
print("FAISS vectors:", index.ntotal)

# STEP 4: Ask a question
question = "What is machine learning?"

print("\n========== USER QUESTION ==========")
print(question)

# STEP 5: Generate RAG answer
answer = generate_rag_answer(
    question,
    index,
    chunks,
    llm
)

# STEP 6: Display final answer
print("\n========== FINAL RAG ANSWER ==========")
print(answer)