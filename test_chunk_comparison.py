
from backend.document_loader import load_document
from backend.text_splitter import split_documents


# Load original document
documents = load_document(
    "documents/Python_Notes.txt"
)

print("Original Documents:", len(documents))


# Experiment 1
chunks_100 = split_documents(
    documents,
    chunk_size=100,
    chunk_overlap=10
)


# Experiment 2
chunks_200 = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)


# Experiment 3
chunks_500 = split_documents(
    documents,
    chunk_size=500,
    chunk_overlap=50
)


# Compare results
print("\n========== COMPARISON ==========")

print("Chunk Size 100:", len(chunks_100))

print("Chunk Size 200:", len(chunks_200))

print("Chunk Size 500:", len(chunks_500))


# Display chunks from experiment 2
print("\n========== CHUNK DETAILS ==========")

for index, chunk in enumerate(chunks_200):

    print("\nChunk:", index + 1)

    print("Content:", chunk.page_content)

    print("Length:", len(chunk.page_content))

    print("Metadata:", chunk.metadata)
