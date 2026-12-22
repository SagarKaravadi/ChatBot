
from backend.embeddings import (
    load_embedding_model
)

from sklearn.metrics.pairwise import cosine_similarity

# STEP 1: Load embedding model

model = load_embedding_model()

# STEP 2: Create sentences

sentences = [
    "Python is a programming language.",
    "Python is used for software development.",
    "Python is which language."
    # "What is the python."
    # "I like playing cricket."
]

# STEP 3: Generate embeddings

embeddings = model.encode(sentences)

# STEP 4: Compare first sentence with other sentences

similarities = cosine_similarity(
    [embeddings[0]],
    embeddings
)

# STEP 5: Display results

print("\n========== SIMILARITY RESULTS ==========")

for index, sentence in enumerate(sentences):

    print("\nSentence:", sentence)

    print(
        "Similarity Score:",
        round(float(similarities[0][index]), 4)
    )