
from sentence_transformers import CrossEncoder


# Load the reranking model only when first needed
_reranker_model = None


def load_reranker_model():
    global _reranker_model

    if _reranker_model is None:
        _reranker_model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    return _reranker_model


def rerank_chunks(question, retrieved_chunks, top_n=3):

    # STEP 1: Check retrieved chunks
    if not retrieved_chunks:
        return []

    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    # STEP 2: Load reranking model
    model = load_reranker_model()

    # STEP 3: Prepare question and chunk pairs
    pairs = [
        (question, chunk["content"])
        for chunk in retrieved_chunks
    ]

    # STEP 4: Calculate relevance scores
    scores = model.predict(pairs)

    # STEP 5: Attach scores to retrieved chunks
    reranked_chunks = []

    for chunk, score in zip(retrieved_chunks, scores):

        result = chunk.copy()
        result["rerank_score"] = float(score)

        reranked_chunks.append(result)

    # STEP 6: Sort by relevance score
    reranked_chunks.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    # STEP 7: Return the best chunks
    return reranked_chunks[:top_n]
