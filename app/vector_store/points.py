from uuid import uuid5, NAMESPACE_URL

from qdrant_client import models
from langchain_core.documents import Document


def create_point(
    document: Document,
    vector: list[float],
    document_id: str,
    chunk_index: int,
) -> models.PointStruct:

    stable_identity = (
        f"{document_id}:{chunk_index}"
    )

    point_id = str(
        uuid5(NAMESPACE_URL, stable_identity)
    )

    payload = {
        "text": document.page_content,
        "document_id": document_id,
        "chunk_index": chunk_index,
        **document.metadata,
    }

    return models.PointStruct(
        id=point_id,
        vector=vector,
        payload=payload,
    )