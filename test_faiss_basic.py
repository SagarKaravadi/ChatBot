
# import faiss
# import numpy as np


# # STEP 1: Create sample vectors

# vectors = np.array(
#     [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9],
#         [2, 3, 4]
#     ],
#     dtype="float32"
# )


# # STEP 2: Get vector dimensions

# dimension = vectors.shape[1]

# print("Vector dimensions:", dimension)


# # STEP 3: Create FAISS index

# index = faiss.IndexFlatL2(dimension)


# # STEP 4: Add vectors to FAISS

# index.add(vectors)


# # STEP 5: Check number of stored vectors

# print("Total vectors stored:", index.ntotal)




import faiss
import numpy as np


# Step 1: Create three sample vectors
vectors = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0]
], dtype="float32")


# Step 2: Get vector dimensions
dimension = vectors.shape[1]

print("Vector dimensions:", dimension)


# Step 3: Create FAISS index
index = faiss.IndexFlatL2(dimension)

print("FAISS index created")


# Step 4: Add vectors to FAISS
index.add(vectors)

print("Total vectors stored:", index.ntotal)


# Step 5: Create a query vector
query = np.array([
    [0.9, 0.1, 0.0]
], dtype="float32")


# Step 6: Search for the two nearest vectors
distances, indices = index.search(query, 3)


# Step 7: Display results
print("\nDistances:")
print(distances)

print("\nIndices:")
print(indices)
