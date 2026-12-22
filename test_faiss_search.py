
# import faiss
# import numpy as np


# # STEP 1: Create document vectors

# vectors = np.array(
#     [
#         [1, 2, 3],
#         [4, 5, 6],
#         [7, 8, 9],
#         [2, 3, 4]
#     ],
#     dtype="float32"
# )


# # STEP 2: Create FAISS index

# dimension = vectors.shape[1]

# index = faiss.IndexFlatL2(dimension)


# # STEP 3: Add vectors

# index.add(vectors)


# # STEP 4: Create query vector

# query = np.array(
#     [[1, 2, 4]],
#     dtype="float32"
# )


# # STEP 5: Search for nearest vectors

# distances, indices = index.search(
#     query,
#     k=2
# )


# # STEP 6: Display results

# print("Distances:", distances)

# print("Indices:", indices)


# # STEP 7: Display matching vectors

# for index_number in indices[0]:

#     print("\nMatching vector:")
#     print(vectors[index_number])




import faiss
import numpy as np

# STEP 1: Create sample document embeddings
document_vectors = np.array([
    [1.0, 0.0],
    [0.0, 1.0],
    [0.0, 0.0]
], dtype="float32")

# STEP 2: Get vector dimensions
dimension = document_vectors.shape[1]

# STEP 3: Create FAISS index
index = faiss.IndexFlatL2(dimension)

# STEP 4: Add document vectors
index.add(document_vectors)

# STEP 5: Create user query vector
query_embedding = np.array([
    [0.9, 0.1]
], dtype="float32")

# STEP 6: Search for 2 nearest vectors
distances, indices = index.search(
    query_embedding,
    k=2
)

# STEP 7: Display results
print("Total vectors:", index.ntotal)

print("\nDistances:")
print(distances)

print("\nIndices:")
print(indices)

# STEP 8: Display matching vectors
for i in range(len(indices[0])):

    vector_index = indices[0][i]

    print("\nResult:", i + 1)
    print("Vector Index:", vector_index)
    print("Distance:", distances[0][i])
