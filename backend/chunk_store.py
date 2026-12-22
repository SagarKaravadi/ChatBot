
import pickle
from pathlib import Path


def save_chunks(chunks, file_path):

    path = Path(file_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(path, "wb") as file:
        pickle.dump(chunks, file)

    print(f"Chunks saved successfully at: {path}")


def load_chunks(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Chunks file not found: {path}"
        )

    with open(path, "rb") as file:
        chunks = pickle.load(file)

    print("Chunks loaded successfully!")

    return chunks
