from dotenv import load_dotenv

from langchain_core.documents import Document
from qdrant_client import models

from app.embeddings.provider import (
    get_embedding_model,
    embed_documents,
)

from app.vector_store.client import get_qdrant_client
from app.vector_store.collections import (
    create_collection,
    COLLECTION_NAME,
)

load_dotenv()

client = get_qdrant_client()

create_collection(client)

embedding_model = get_embedding_model()


documents = [
    Document(
        page_content="The prince inherited the throne after his father died.",
        metadata={
            "book_id": "novel_001",
            "chapter": 1,
            "chunk_index": 0,
        },
    ),
    Document(
        page_content="The king's death led to his son becoming the new ruler.",
        metadata={
            "book_id": "novel_001",
            "chapter": 1,
            "chunk_index": 1,
        },
    ),
    Document(
        page_content="Maya hid the letter from her brother.",
        metadata={
            "book_id": "novel_002",
            "chapter": 4,
            "chunk_index": 0,
        },
    ),
]


# Step 1: Generate embeddings
vectors = embed_documents(
    documents,
    embedding_model,
)


# Step 2: Build Qdrant points
points = []

for index, (document, vector) in enumerate(
    zip(documents, vectors)
):

    point = models.PointStruct(
        id=index + 1,
        vector=vector,
        payload={
            "text": document.page_content,
            **document.metadata,
        },
    )

    points.append(point)


# Step 3: Insert points
client.upsert(
    collection_name=COLLECTION_NAME,
    points=points,
    wait=True,
)


# Step 4: Verify storage
info = client.get_collection(COLLECTION_NAME)

print("Inserted points:", len(points))
print("Total points in database:", info.points_count)