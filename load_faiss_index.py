
# import numpy as np

# from backend.document_loader import load_document
# from backend.text_splitter import split_documents
# from backend.embeddings import generate_embedding
# from backend.faiss_store import load_faiss_index

# # STEP 1: Load documents and recreate chunks
# documents = load_document(
#     "documents/Python_Notes.txt"
# )

# chunks = split_documents(
#     documents,
#     chunk_size=200,
#     chunk_overlap=30
# )

# print("Total chunks:", len(chunks))

# # STEP 2: Load saved FAISS index
# index = load_faiss_index(
#     "vector_db/documents.index"
# )

# print("Vectors in FAISS:", index.ntotal)
# print("Vector dimensions:", index.d)

# # STEP 3: Enter user question
# question = "What is Python?"

# print("\nUser Question:", question)

# # STEP 4: Generate query embedding
# query_embedding = generate_embedding(question)

# query_vector = np.array(
#     [query_embedding],
#     dtype="float32"
# )

# # STEP 5: Search saved FAISS index
# k = min(3, index.ntotal)

# distances, indices = index.search(
#     query_vector,
#     k
# )

# # STEP 6: Display retrieved chunks
# print("\n========== SEARCH RESULTS ==========")

# for i, idx in enumerate(indices[0]):

#     if idx == -1:
#         continue

#     print("\nResult:", i + 1)
#     print("Chunk Index:", idx)
#     print("Distance:", distances[0][i])

#     print("Original Text:")
#     print(chunks[idx].page_content)

#     print("Metadata:")
#     print(chunks[idx].metadata)






import numpy as np

from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents
from backend.embeddings import generate_embedding
from backend.faiss_store import load_faiss_index

# STEP 1: Load all original documents
documents = load_documents_from_folder("documents")

print("Total documents:", len(documents))

# STEP 2: Recreate chunks in the same order
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))

# STEP 3: Load saved FAISS index
index = load_faiss_index(
    "vector_db/documents.index"
)

print("Vectors in FAISS:", index.ntotal)
print("Vector dimensions:", index.d)

# STEP 4: Enter user question
question = "What is supervised learning?"

print("\nUser Question:", question)

# STEP 5: Generate question embedding
query_embedding = generate_embedding(question)

query_vector = np.array(
    [query_embedding],
    dtype="float32"
)

# STEP 6: Search saved index
k = min(3, index.ntotal)

distances, indices = index.search(
    query_vector,
    k
)

# STEP 7: Display retrieved chunks
print("\n========== SEARCH RESULTS ==========")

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
