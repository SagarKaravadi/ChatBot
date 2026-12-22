
from backend.document_loader import load_document
from backend.text_splitter import split_documents


# Step 1: Load document
documents = load_document(
    "documents/Python_Notes.txt"
)

print("Original documents:", len(documents))


# Step 2: Split documents
chunks = split_documents(documents)


# Step 3: Display results
print("Total chunks:", len(chunks))


# Step 4: Display every chunk
for index, chunk in enumerate(chunks):

    print("\n======================")

    print("Chunk Number:", index + 1)

    print("Content:")
    print(chunk.page_content)

    print("Metadata:")
    print(chunk.metadata)
