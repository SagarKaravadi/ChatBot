
# from backend.document_loader import load_document
# from backend.text_splitter import split_documents
# from backend.embeddings import generate_embeddings
# from backend.faiss_store import (
#     create_faiss_index,
#     save_faiss_index
# )

# # STEP 1: Load documents
# documents = load_document(
#     "documents/Python_Notes.txt"
# )

# print("Total documents:", len(documents))

# # STEP 2: Split documents into chunks
# chunks = split_documents(
#     documents,
#     chunk_size=200,
#     chunk_overlap=30
# )

# print("Total chunks:", len(chunks))

# # STEP 3: Extract text from chunks
# chunk_texts = [
#     chunk.page_content for chunk in chunks
# ]

# # STEP 4: Generate embeddings
# embeddings = generate_embeddings(chunk_texts)

# print("Embedding shape:", embeddings.shape)

# # STEP 5: Create FAISS index
# index = create_faiss_index(embeddings)

# print("Total vectors:", index.ntotal)

# # STEP 6: Save FAISS index
# save_faiss_index(
#     index,
#     "vector_db/documents.index"
# )

# print("Saving process completed!")



from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings
from backend.chunk_store import save_chunks
from backend.faiss_store import (
    create_faiss_index,
    save_faiss_index
)

# STEP 1: Load all documents
documents = load_documents_from_folder("documents")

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

# STEP 4: Generate embeddings
embeddings = generate_embeddings(chunk_texts)

print("Embedding shape:", embeddings.shape)

# STEP 5: Create FAISS index
index = create_faiss_index(embeddings)

print("Total vectors:", index.ntotal)

# STEP 6: Save FAISS index
save_faiss_index(
    index,
    "vector_db/documents.index"
)

print("Saving process completed!")
# STEP 7: Save document chunks
save_chunks(
    chunks,
    "vector_db/chunks.pkl"
)
