from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from qdrant_client import QdrantClient

from app.embeddings.provider import embed_documents
from app.vector_store.points import create_point
from app.vector_store.collections import COLLECTION_NAME


BATCH_SIZE = 64


def index_chunks(
    chunks: list[Document],
    document_id: str,
    embedding_model: Embeddings,
    client: QdrantClient,
) -> int:

    total_indexed = 0

    for start in range(0, len(chunks), BATCH_SIZE):

        batch = chunks[start : start + BATCH_SIZE]

        # 1. Generate embeddings for this batch
        vectors = embed_documents(
            batch,
            embedding_model,
        )

        # 2. Construct database points
        points = []

        for offset, (chunk, vector) in enumerate(
            zip(batch, vectors)
        ):

            chunk_index = start + offset

            point = create_point(
                document=chunk,
                vector=vector,
                document_id=document_id,
                chunk_index=chunk_index,
            )

            points.append(point)

        # 3. Store this batch
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points,
            wait=True,
        )

        total_indexed += len(points)

        print(
            f"Indexed {total_indexed}/{len(chunks)} chunks"
        )

    return total_indexed