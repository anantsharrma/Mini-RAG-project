from dotenv import load_dotenv

from app.embeddings.provider import get_embedding_model

load_dotenv()

embeddings = get_embedding_model()

texts = [
    "The prince inherited the throne after his father died.",
    "The king's death led to his son becoming ruler.",
    "Maya hid a letter from her brother.",
]

# Embed documents
vectors = embeddings.embed_documents(texts)

print("Number of vectors:", len(vectors))
print("Dimensions:", len(vectors[0]))

# Embed a query
query = "Who became king after the previous king died?"
query_vector = embeddings.embed_query(query)

print("Query dimensions:", len(query_vector))
print("First 10 values:", query_vector[:10])