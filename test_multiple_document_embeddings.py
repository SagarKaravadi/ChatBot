
from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings

# STEP 1: Load all documents
documents = load_documents_from_folder("documents")

# STEP 2: Split all documents
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

# STEP 3: Extract text from chunks
chunk_texts = [
    chunk.page_content
    for chunk in chunks
]

print("Total chunks:", len(chunk_texts))

# STEP 4: Generate embeddings
embeddings = generate_embeddings(chunk_texts)

# STEP 5: Display embedding information
print("Embedding shape:", embeddings.shape)
print("Embedding type:", type(embeddings))
print("First embedding dimensions:", len(embeddings[0]))
