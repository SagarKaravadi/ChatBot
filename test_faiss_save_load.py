
import faiss
import json
import numpy as np
from pathlib import Path

from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import load_embedding_model


# STEP 1: Create the vector database folder

vector_db_path = Path("vector_db")
vector_db_path.mkdir(exist_ok=True)


# STEP 2: Load the embedding model

print("Loading embedding model...")

model = load_embedding_model()

print("Model loaded successfully!")


# STEP 3: Load the document

documents = load_document("documents/Python_Notes.txt")

print("Documents loaded:", len(documents))


# STEP 4: Split the document into chunks

chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))


# STEP 5: Extract text from chunks

texts = [chunk.page_content for chunk in chunks]


# STEP 6: Generate embeddings

embeddings = model.encode(texts)

embeddings = np.asarray(
    embeddings,
    dtype="float32"
)

print("Embedding shape:", embeddings.shape)


# STEP 7: Create FAISS index

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("FAISS index created!")
print("Vectors stored:", index.ntotal)


# STEP 8: Save FAISS index

index_file = vector_db_path / "faiss_index.bin"

faiss.write_index(index, str(index_file))

print("FAISS index saved successfully!")


# STEP 9: Save chunks and metadata as JSON

chunks_file = vector_db_path / "chunks.json"

chunks_data = []

for chunk in chunks:

    chunk_data = {
        "page_content": chunk.page_content,
        "metadata": chunk.metadata
    }

    chunks_data.append(chunk_data)


with open(chunks_file, "w", encoding="utf-8") as file:

    json.dump(
        chunks_data,
        file,
        indent=4,
        ensure_ascii=False
    )

print("Chunks saved successfully!")


# STEP 10: Load the saved FAISS index

loaded_index = faiss.read_index(str(index_file))

print("\nSaved FAISS index loaded!")
print("Vectors loaded:", loaded_index.ntotal)


# STEP 11: Load the saved chunks

with open(chunks_file, "r", encoding="utf-8") as file:

    loaded_chunks = json.load(file)

print("Saved chunks loaded:", len(loaded_chunks))


# STEP 12: Ask a question

query = "What is an integer in Python?"


# STEP 13: Convert question into an embedding

query_embedding = model.encode([query])

query_embedding = np.asarray(
    query_embedding,
    dtype="float32"
)


# STEP 14: Search the loaded FAISS index

distances, indices = loaded_index.search(
    query_embedding,
    k=2
)


# STEP 15: Display retrieved chunks

print("\n========== SEARCH RESULTS ==========")

for rank, chunk_index in enumerate(indices[0], start=1):

    if chunk_index == -1:
        continue

    print("\nRank:", rank)

    print("Distance:", distances[0][rank - 1])

    print("Content:")
    print(loaded_chunks[chunk_index]["page_content"])

    print("Metadata:")
    print(loaded_chunks[chunk_index]["metadata"])
