
from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings
from backend.faiss_store import create_faiss_index
from backend.retriever import retrieve_relevant_chunks

# STEP 1: Load document
documents = load_document(
    "documents/Python_Notes.txt"
)

# STEP 2: Split document
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))

# STEP 3: Generate document embeddings
chunk_texts = [
    chunk.page_content for chunk in chunks
]

embeddings = generate_embeddings(chunk_texts)

# STEP 4: Create FAISS index
index = create_faiss_index(embeddings)

print("Total vectors:", index.ntotal)

# STEP 5: Ask a question
question = "What is Python?"

print("\nUser Question:", question)

# STEP 6: Retrieve relevant chunks
results = retrieve_relevant_chunks(
    question,
    index,
    chunks,
    top_k=3
)

# STEP 7: Display results
print("\n========== RETRIEVED CHUNKS ==========")

for i, result in enumerate(results):

    print("\nResult:", i + 1)
    print("Distance:", result["distance"])
    print("Content:", result["content"])
    print("Metadata:", result["metadata"])