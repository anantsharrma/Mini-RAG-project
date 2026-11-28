import re
from collections.abc import Sequence

from langchain_core.documents import Document
from langchain_core.documents.transformers import (
    BaseDocumentTransformer,
)


class DocumentNormalizer(BaseDocumentTransformer):

    def transform_documents(
        self,
        documents: Sequence[Document],
        **kwargs,
    ) -> list[Document]:

        normalized_documents = []

        for document in documents:
            text = document.page_content

            # Normalize line endings
            text = text.replace("\r\n", "\n").replace("\r", "\n")

            # Remove trailing whitespace from each line
            lines = [line.rstrip() for line in text.split("\n")]
            text = "\n".join(lines)

            # Collapse excessive blank lines
            text = re.sub(r"\n{3,}", "\n\n", text)

            # Create a new Document
            normalized_document = Document(
                page_content=text.strip(),
                metadata=dict(document.metadata),
                id=document.id,
            )

            # Keep only documents with usable content
            if normalized_document.page_content.strip():
                normalized_documents.append(
                    normalized_document
                )

        return normalized_documents
