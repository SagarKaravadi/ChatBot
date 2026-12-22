
from pathlib import Path

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader
)

def load_document(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    extension = path.suffix.lower()

    if extension == ".txt":
        loader = TextLoader(
            str(path),
            encoding="utf-8"
        )

    elif extension == ".pdf":
        loader = PyPDFLoader(str(path))

    elif extension == ".docx":
        loader = Docx2txtLoader(str(path))

    else:
        raise ValueError(
            "Unsupported file format. "
            "Use PDF, TXT or DOCX."
        )

    documents = loader.load()

    return documents





from pathlib import Path

def load_documents_from_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder_path}"
        )

    if not folder.is_dir():
        raise NotADirectoryError(
            f"Not a folder: {folder_path}"
        )

    supported_extensions = {".txt", ".pdf", ".docx"}

    all_documents = []

    for file_path in sorted(folder.iterdir()):

        if file_path.is_file() and file_path.suffix.lower() in supported_extensions:

            documents = load_document(file_path)

            all_documents.extend(documents)

    return all_documents
