
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.rag_pipeline import (
    create_knowledge_base,
    generate_rag_answer
)

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

if not api_key:
    raise RuntimeError("Groq API key is missing!")

# Initialize Groq
llm = ChatGroq(
    model=model_name,
    temperature=0.2,
    max_tokens=300,
    timeout=30,
    api_key=api_key
)

# Create knowledge base from all documents
index, chunks = create_knowledge_base("documents")

print("Total chunks:", len(chunks))
print("Total vectors:", index.ntotal)

# Ask a question
question = "What are the four principles of OOP?"

answer = generate_rag_answer(
    question=question,
    index=index,
    chunks=chunks,
    llm=llm
)

print("\n========== RAG ANSWER ==========")
print(answer)
