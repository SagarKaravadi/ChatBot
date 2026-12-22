
# from sentence_transformers import SentenceTransformer


# # Load the embedding model only once
# def load_embedding_model():

#     model = SentenceTransformer(
#         "sentence-transformers/all-MiniLM-L6-v2"
#     )

#     return model


# # Generate embedding for one text
# def generate_embedding(model, text):

#     embedding = model.encode(text)

#     return embedding


# # Generate embeddings for multiple texts
# def generate_embeddings(model, texts):

#     embeddings = model.encode(texts)

#     return embeddings





from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def generate_embedding(text):
    embedding = model.encode(text)
    return embedding


def generate_embeddings(chunks):

    # STEP 1: Extract plain text from each chunk
    texts = []

    for chunk in chunks:

        if isinstance(chunk, str):
            texts.append(chunk)

        elif hasattr(chunk, "page_content"):
            texts.append(chunk.page_content)

        else:
            raise TypeError(
                f"Unsupported chunk type: {type(chunk)}"
            )

    # STEP 2: Check whether text is available
    if not texts:
        raise ValueError("No text available for embedding.")

    # STEP 3: Generate embeddings
    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    # STEP 4: Return numerical vectors
    return embeddings
