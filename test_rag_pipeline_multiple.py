from backend.rag_pipeline import create_knowledge_base

# Load all documents from the folder
index, chunks = create_knowledge_base("documents")

print("\n========== MULTIPLE DOCUMENT RAG ==========")

print("Total chunks:", len(chunks))
print("Total vectors:", index.ntotal)
print("Vector dimensions:", index.d)

print("\n========== DOCUMENT SOURCES ==========")

sources = set()

for chunk in chunks:
    sources.add(chunk.metadata.get("source"))

for source in sorted(sources):
    print(source)