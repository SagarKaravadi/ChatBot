
from backend.faiss_store import load_faiss_index
from backend.chunk_store import load_chunks
from backend.retriever import retrieve_relevant_chunks

# STEP 1: Load saved FAISS index
index = load_faiss_index(
    "vector_db/documents.index"
)

# STEP 2: Load saved document chunks
chunks = load_chunks(
    "vector_db/chunks.pkl"
)

# STEP 3: Verify both files
print("Total vectors:", index.ntotal)
print("Total chunks:", len(chunks))

if index.ntotal != len(chunks):
    raise ValueError(
        "FAISS index and chunks do not match!"
    )

# STEP 4: Ask a question
question = "What is supervised learning?"

# STEP 5: Retrieve relevant chunks
results = retrieve_relevant_chunks(
    question,
    index,
    chunks,
    top_k=3
)

# STEP 6: Display results
print("\n========== SAVED KNOWLEDGE BASE RESULTS ==========")

for i, result in enumerate(results, start=1):

    print("\nResult:", i)
    print("Content:", result["content"])
    print("Source:", result["metadata"].get("source"))
    print("Distance:", result["distance"])
