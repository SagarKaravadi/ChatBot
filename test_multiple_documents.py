from backend.document_loader import load_documents_from_folder

# Load all supported documents
documents = load_documents_from_folder("documents")

# Print total documents/pages
print("Total loaded documents:", len(documents))

# Display document information
for i, document in enumerate(documents, start=1):

    print("\n========== DOCUMENT", i, "==========")

    print("Source:", document.metadata.get("source"))

    print("Content:")
    print(document.page_content[:200])
    print("Preview length:", len(document.page_content[:200]))
    print("Full content length:", len(document.page_content))

    print("Metadata:", document.metadata)
