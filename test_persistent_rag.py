
from backend.rag_pipeline import load_or_create_knowledge_base

# Load or create persistent knowledge base
index, chunks = load_or_create_knowledge_base("documents")

print("\n========== PERSISTENT RAG TEST ==========")

print("Total vectors:", index.ntotal)
print("Total chunks:", len(chunks))

# Test another question
from backend.retriever import retrieve_relevant_chunks

question = "What are the four principles of OOP?"

results = retrieve_relevant_chunks(
    question,
    index,
    chunks,
    top_k=3
)

print("\nQuestion:", question)

for i, result in enumerate(results, start=1):

    print("\nResult:", i)
    print("Source:", result["metadata"].get("source"))
    print("Content:", result["content"])
    print("Distance:", result["distance"])
