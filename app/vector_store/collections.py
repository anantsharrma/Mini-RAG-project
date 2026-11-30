from qdrant_client import QdrantClient, models


COLLECTION_NAME = "writer_chunks"

VECTOR_SIZE = 768


def create_collection(
    client: QdrantClient,
) -> None:

    if client.collection_exists(COLLECTION_NAME):
        print(f"Collection '{COLLECTION_NAME}' already exists.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE,
        ),
    )

    print(f"Collection '{COLLECTION_NAME}' created.")