import faiss
import numpy as np
from pathlib import Path


def create_faiss_index(embeddings):
    embeddings = np.array(embeddings, dtype="float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def save_faiss_index(index, file_path):
    faiss.write_index(index, file_path)

    print(f"FAISS index saved successfully at: {file_path}")

def load_faiss_index(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"FAISS index not found: {file_path}"
        )

    # Load saved FAISS index
    index = faiss.read_index(str(path))

    print("FAISS index loaded successfully!")

    return index