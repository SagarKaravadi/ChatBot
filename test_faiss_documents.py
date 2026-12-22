# import faiss
# import numpy as np

# from backend.document_loader import load_document
# from backend.text_splitter import split_documents
# from backend.embeddings import load_embedding_model


# # STEP 1: Load embedding model

# print("Loading embedding model...")

# model = load_embedding_model()

# print("Model loaded successfully!")


# # STEP 2: Load Python document

# documents = load_document(
#     "documents/Python_Notes.txt"
# )

# print("\nDocuments loaded:", len(documents))


# # STEP 3: Split document

# chunks = split_documents(
#     documents,
#     chunk_size=200,
#     chunk_overlap=30
# )

# print("Total chunks:", len(chunks))


# # STEP 4: Extract chunk text

# texts = [
#     chunk.page_content
#     for chunk in chunks
# ]


# # STEP 5: Generate embeddings

# embeddings = model.encode(texts)

# # FAISS requires float32 vectors

# embeddings = np.asarray(
#     embeddings,
#     dtype="float32"
# )

# print("Embedding shape:", embeddings.shape)


# # STEP 6: Create FAISS index

# dimension = embeddings.shape[1]

# index = faiss.IndexFlatL2(dimension)


# # STEP 7: Add document embeddings

# index.add(embeddings)

# print("\nFAISS index created!")

# print("Vectors stored:", index.ntotal)


# # STEP 8: Create user question

# query = "What is an integer in Python?"


# # STEP 9: Generate query embedding

# query_embedding = model.encode([query])

# query_embedding = np.asarray(
#     query_embedding,
#     dtype="float32"
# )


# # STEP 10: Search FAISS

# distances, indices = index.search(
#     query_embedding,
#     k=2
# )


# # STEP 11: Display retrieved chunks

# print("\n========== FAISS SEARCH RESULTS ==========")

# for rank, chunk_index in enumerate(indices[0], start=1):

#     print("\nRank:", rank)

#     print("Distance:", distances[0][rank - 1])

#     print("Content:")
#     print(chunks[chunk_index].page_content)

#     print("Metadata:")
#     print(chunks[chunk_index].metadata)





from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import load_embedding_model, generate_embeddings
from backend.faiss_store import create_faiss_index


# STEP 1: Load embedding model

print("Loading embedding model...")

model = load_embedding_model()

print("Embedding model loaded successfully!")


# STEP 2: Load document

documents = load_document(
    "documents/Python_Notes.txt"
)

print("Original documents:", len(documents))


# STEP 3: Split document into chunks

chunks = split_documents(documents)

print("Total chunks:", len(chunks))


# STEP 4: Extract text from chunks

texts = [
    chunk.page_content
    for chunk in chunks
]

print("\nChunk texts:")
for i, text in enumerate(texts):
    print(f"Chunk {i + 1}: {text}")


# STEP 5: Generate embeddings

embeddings = generate_embeddings(model, texts)

print("\nEmbedding shape:", embeddings.shape)


# STEP 6: Create FAISS index

index = create_faiss_index(embeddings)


# STEP 7: Display index information

print("\n========== FAISS INFORMATION ==========")

print("Total vectors:", index.ntotal)

print("Vector dimensions:", index.d)

print("FAISS index created successfully!")
