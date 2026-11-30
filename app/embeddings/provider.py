from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

def get_embedding_model() -> GoogleGenerativeAIEmbeddings:
    return GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-2",
        output_dimensionality=768,
    )
def embed_documents(
    documents: list[Document],
    embedding_model: Embeddings,
) -> list[list[float]]:

    texts = [
        document.page_content
        for document in documents
    ]

    return embedding_model.embed_documents(texts)


def embed_query(
    query: str,
    embedding_model: Embeddings,
) -> list[float]:

    return embedding_model.embed_query(query)