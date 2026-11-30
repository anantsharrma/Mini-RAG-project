import os

from qdrant_client import QdrantClient


def get_qdrant_client() -> QdrantClient:
    url = os.getenv("QDRANT_URL")
    api_key = os.getenv("QDRANT_API_KEY")

    if not url:
        raise ValueError("QDRANT_URL is missing")

    if not api_key:
        raise ValueError("QDRANT_API_KEY is missing")

    client = QdrantClient(
        url=url,
        api_key=api_key,
    )

    return client