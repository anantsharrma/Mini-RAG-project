from dotenv import load_dotenv

from app.vector_store.client import get_qdrant_client

load_dotenv()

client = get_qdrant_client()

collections = client.get_collections()

print("Successfully connected to Qdrant!")

print("Existing collections:")

for collection in collections.collections:
    print("-", collection.name)