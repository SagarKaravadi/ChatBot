
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Two example vectors
vector_a = np.array([1, 2, 3])

# vector_b = np.array([3, 2, 1])
vector_b = np.array([-1, -2, -3])

# Calculate cosine similarity
score = cosine_similarity(
    [vector_a],
    [vector_b]
)

print("Cosine Similarity:", score[0][0])