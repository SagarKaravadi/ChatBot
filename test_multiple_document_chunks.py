
from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents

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

# STEP 3: Display chunk information
for i, chunk in enumerate(chunks, start=1):

    print("\n========== CHUNK", i, "==========")

    print("Content:")
    print(chunk.page_content)

    print("Metadata:")
    print(chunk.metadata)
