
from langchain_core.documents import Document

from app.ingestion.chunking import (
    create_text_splitter,
    split_documents,
)


def test_split_documents():
    document = Document(
        page_content=(
            "This is a test document. " * 100
        ),
        metadata={
            "source": "test.txt",
            "document_id": "doc_001",
        },
    )

    splitter = create_text_splitter(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = split_documents(
        [document],
        splitter,
    )

    assert len(chunks) > 1

    assert all(
        len(chunk.page_content) <= 200
        for chunk in chunks
    )

    assert all(
        chunk.metadata["document_id"] == "doc_001"
        for chunk in chunks
    )

    assert all(
        "start_index" in chunk.metadata
        for chunk in chunks
    )
