from backend.document_loader import load_documents_from_folder
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings
from backend.faiss_store import create_faiss_index
from backend.retriever import retrieve_relevant_chunks


# STEP 1: Load all documents
documents = load_documents_from_folder("documents")

# STEP 2: Split documents into chunks
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

# STEP 3: Extract text from chunks
chunk_texts = [chunk.page_content for chunk in chunks]

# STEP 4: Generate embeddings
embeddings = generate_embeddings(chunk_texts)

# STEP 5: Create one combined FAISS index
index = create_faiss_index(embeddings)


# STEP 6: Ask questions from different topics
questions = [
    "What is supervised learning?",
    "What are the four principles of OOP?",
    "What is a Python function?",
    "What is a dictionary in Python?"
]


# STEP 7: Retrieve relevant chunks
for question in questions:

    print("\n===================================")
    print("QUESTION:", question)

    results = retrieve_relevant_chunks(
        question,
        index,
        chunks,
        top_k=2
    )

    for rank, result in enumerate(results, start=1):

        print("\nResult:", rank)
        print("Source:", result["metadata"].get("source"))
        print("Distance:", result["distance"])
        print("Content:", result["content"])