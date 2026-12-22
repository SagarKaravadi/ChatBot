
from backend.document_loader import load_document
from backend.text_splitter import split_documents
from backend.embeddings import load_embedding_model

from sklearn.metrics.pairwise import cosine_similarity

# STEP 1: Load embedding model

print("Loading embedding model...")

model = load_embedding_model()

# STEP 2: Load document

documents = load_document(
    "documents/Python_Notes.txt"
)

print("Documents loaded:", len(documents))

# STEP 3: Split document into chunks

chunks = split_documents(
    documents,
    chunk_size=200,
    chunk_overlap=30
)

print("Total chunks:", len(chunks))

# STEP 4: Extract chunk text

texts = [
    chunk.page_content
    for chunk in chunks
]

# STEP 5: Generate chunk embeddings

document_embeddings = model.encode(texts)

# STEP 6: Get user question

# query = "What is an Tuple in Python?"
# query = "How do we store text in Python?"
# query = "What is a list?"
query = "What is a dictionary?"

# STEP 7: Generate query embedding

query_embedding = model.encode([query])

# STEP 8: Calculate similarity

scores = cosine_similarity(
    query_embedding,
    document_embeddings
)[0]

# STEP 9: Find most relevant chunk

ranked_results = sorted(
    enumerate(scores),
    key=lambda item: item[1],
    reverse=True
)

# STEP 10: Display results

print("\n========== SEARCH RESULTS ==========")

print("User Question:", query)

for rank, (index, score) in enumerate(
    ranked_results,
    start=1
):

    print("\nRank:", rank)

    print("Similarity Score:", round(float(score), 4))

    print("Chunk Content:")
    print(chunks[index].page_content)

    print("Metadata:")
    print(chunks[index].metadata)

# STEP 11: Display best matching chunk

best_index = ranked_results[0][0]

print("\n========== BEST MATCH ==========")

print(chunks[best_index].page_content)