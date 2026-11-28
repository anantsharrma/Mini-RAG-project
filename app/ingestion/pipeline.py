from pathlib import Path

from app.ingestion.loaders import load_file
from app.ingestion.preprocessing import DocumentNormalizer
from app.ingestion.identity import (
    calculate_file_hash,
    attach_document_identity,
)
from app.ingestion.chunking import (
    create_text_splitter,
    split_documents,
)


def ingest_file(
    file_path: str | Path,
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
):
    # 1. Generate stable source identity
    file_hash = calculate_file_hash(file_path)

    # 2. Load source into LangChain Documents
    documents = load_file(file_path)

    # 3. Attach our source identity and metadata
    documents = attach_document_identity(
        documents,
        file_path,
        file_hash,
    )

    # 4. Normalize and validate documents
    normalizer = DocumentNormalizer()
    clean_documents = normalizer.transform_documents(
        documents
    )

    # 5. Configure the text splitter
    splitter = create_text_splitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    # 6. Split documents into chunks
    chunks = split_documents(
        clean_documents,
        splitter,
    )

    return {
        "document_id": file_hash,
        "source_documents": clean_documents,
        "chunks": chunks,
    }
