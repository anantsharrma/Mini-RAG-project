from dotenv import load_dotenv

from app.embeddings.provider import (
    get_embedding_model,
    embed_query,
)

from app.vector_store.client import get_qdrant_client
from app.vector_store.collections import COLLECTION_NAME

load_dotenv()

client = get_qdrant_client()

embedding_model = get_embedding_model()


query = "Who became ruler after the king died?"

query_vector = embed_query(
    query,
    embedding_model,
)


results = client.query_points(
    collection_name=COLLECTION_NAME,
    query=query_vector,
    limit=3,
    with_payload=True,
)


for result in results.points:

    print("\nText:")
    print(result.payload["text"])

    print("Book:", result.payload["book_id"])
    print("Chapter:", result.payload["chapter"])

    print("Score:", result.score)