from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import generate_embeddings
from backend.faiss_store import create_faiss_index
from backend.retriever import retrieve_relevant_chunks
from backend.context_builder import build_context
from backend.rag_prompt import build_rag_prompt


# STEP 1: Load documents
documents = load_document(
    "documents/Python_Notes.txt"
)

print("Documents:", len(documents))


# STEP 2: Split documents
chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Chunks:", len(chunks))


# STEP 3: Generate document embeddings
chunk_texts = [
    chunk.page_content for chunk in chunks
]

embeddings = generate_embeddings(chunk_texts)


# STEP 4: Create FAISS index
index = create_faiss_index(embeddings)


# STEP 5: Ask a question
question = "What are Python data types?"

print("\nQuescleartion:", question)


# STEP 6: Retrieve relevant chunks
results = retrieve_relevant_chunks(
    question,
    index,
    chunks,
    top_k=3
)


# STEP 7: Build context
context = build_context(results)

print("\n========== RAG CONTEXT ==========")
print(context)


# STEP 8: Build RAG prompt
prompt = build_rag_prompt(
    question,
    context
)

print("\n========== FINAL RAG PROMPT ==========")
print(prompt)