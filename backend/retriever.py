
import numpy as np

from backend.embeddings import generate_embedding


def retrieve_relevant_chunks(
    question,
    index,
    chunks,
    top_k=3,
    max_distance=None
):
    # STEP 1: Validate Top-K
    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # STEP 2: Check whether the index contains vectors
    if index.ntotal == 0:
        return []

    # STEP 3: Check index and chunk consistency
    if index.ntotal != len(chunks):
        raise ValueError(
            "FAISS index size does not match chunk count."
        )

    # STEP 4: Generate question embedding
    query_embedding = generate_embedding(question)

    # STEP 5: Convert embedding into float32
    query_vector = np.array(
        [query_embedding],
        dtype="float32"
    )

    # STEP 6: Calculate actual retrieval count
    k = min(top_k, index.ntotal)

    # STEP 7: Search FAISS
    distances, indices = index.search(
        query_vector,
        k
    )

    # STEP 8: Collect relevant chunks
    results = []

    for i, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        distance = float(distances[0][i])

        # Optional L2 distance filtering
        if (
            max_distance is not None
            and distance > max_distance
        ):
            continue

        result = {
            "content": chunks[idx].page_content,
            "metadata": chunks[idx].metadata,
            "distance": distance
        }

        results.append(result)

    # STEP 9: Return retrieved chunks
    return results
