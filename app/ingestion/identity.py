import hashlib

from pathlib import Path


def calculate_file_hash(file_path: str | Path) -> str:

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(8192), b""):
            sha256.update(block)

    return sha256.hexdigest()


def attach_document_identity(
    documents,
    file_path: str | Path,
    file_hash: str,
):
    path = Path(file_path)

    for page_number, document in enumerate(documents):
        document.metadata.update({
            "document_id": file_hash,
            "source": str(path),
            "filename": path.name,
            "file_hash": file_hash,
            "page_index": page_number,
        })

    return documents

