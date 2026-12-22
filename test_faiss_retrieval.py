
import numpy as np

from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import (
    generate_embedding,
    generate_embeddings
)
from backend.faiss_store import create_faiss_index


# STEP 1: Load the document
documents = load_document("documents/Python_Notes.txt")

print("Total documents:", len(documents))


# STEP 2: Split documents into chunks
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))


# STEP 3: Extract text from chunks
chunk_texts = [
    chunk.page_content for chunk in chunks
]


# STEP 4: Generate embeddings for document chunks
embeddings = generate_embeddings(chunk_texts)

print("Embedding shape:", embeddings.shape)


# STEP 5: Create FAISS index
index = create_faiss_index(embeddings)

print("Vectors stored in FAISS:", index.ntotal)


# STEP 6: Ask a question
question = "What is Python?"

print("\nUser Question:", question)


# STEP 7: Generate query embedding
query_embedding = generate_embedding(question)

query_vector = np.array(
    [query_embedding],
    dtype="float32"
)


# STEP 8: Search FAISS
k = min(2, index.ntotal)

distances, indices = index.search(
    query_vector,
    k
)


# STEP 9: Retrieve original document chunks
print("\n========== RETRIEVED RESULTS ==========")

for i, idx in enumerate(indices[0]):

    if idx == -1:
        continue

    print("\nResult:", i + 1)
    print("Chunk Index:", idx)
    print("Distance:", distances[0][i])

    print("Original Text:")
    print(chunks[idx].page_content)

    print("Metadata:")
    print(chunks[idx].metadata)
