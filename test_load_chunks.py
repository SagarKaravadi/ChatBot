
from backend.chunk_store import load_chunks

# STEP 1: Load saved chunks
chunks = load_chunks("vector_db/chunks.pkl")

# STEP 2: Display total chunks
print("Total loaded chunks:", len(chunks))

# STEP 3: Display first chunk
print("\nFirst chunk content:")
print(chunks[0].page_content)

# STEP 4: Display first chunk metadata
print("\nFirst chunk metadata:")
print(chunks[0].metadata)
