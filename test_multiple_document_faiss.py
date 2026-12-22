
from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings
from backend.faiss_store import create_faiss_index

# STEP 1: Load all documents
documents = load_documents_from_folder("documents")

print("Total documents:", len(documents))

# STEP 2: Split all documents
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))

# STEP 3: Extract chunk text
chunk_texts = [
    chunk.page_content
    for chunk in chunks
]

# STEP 4: Generate embeddings
embeddings = generate_embeddings(chunk_texts)

print("Embedding shape:", embeddings.shape)

# STEP 5: Create one FAISS index
index = create_faiss_index(embeddings)

# STEP 6: Verify FAISS index
print("\n========== FAISS INDEX DETAILS ==========")

print("Total vectors stored:", index.ntotal)
print("Vector dimensions:", index.d)
print("Is index trained:", index.is_trained)
