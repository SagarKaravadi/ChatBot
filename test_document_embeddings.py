
from backend.document_loader import load_document
from backend.text_splitter import split_documents

from backend.embeddings import (
    load_embedding_model,
    generate_embeddings
)


# STEP 1: Load the embedding model

print("Loading embedding model...")

model = load_embedding_model()

print("Embedding model loaded successfully!")


# STEP 2: Load your document

documents = load_document(
    "documents/Python_Notes.txt"
)

print("\nDocuments loaded:", len(documents))


# STEP 3: Split the document into chunks

chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))


# STEP 4: Extract text from chunks

texts = [
    chunk.page_content
    for chunk in chunks
]


# STEP 5: Generate embeddings

print("\nGenerating embeddings...")

embeddings = generate_embeddings(
    model,
    texts
)

print("Embeddings generated successfully!")


# STEP 6: Display embedding information

print("\n========== EMBEDDING RESULTS ==========")

print("Total chunks:", len(chunks))

print("Total embeddings:", len(embeddings))

print("Vector dimensions:", len(embeddings[0]))


# STEP 7: Display each chunk and its vector

for index, chunk in enumerate(chunks):

    print("\n============================")

    print("Chunk Number:", index + 1)

    print("Chunk Content:")
    print(chunk.page_content)

    print("Metadata:")
    print(chunk.metadata)

    print("Embedding dimensions:")
    print(len(embeddings[index]))

    print("First 5 vector values:")
    print(embeddings[index][:5])
