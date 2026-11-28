
from pathlib import Path
from collections.abc import Iterator
import warnings

from langchain_core.documents import Document
from langchain_core.document_loaders import BaseLoader

from langchain_community.document_loaders import (
    DirectoryLoader,
    TextLoader,
    PyMuPDFLoader,
    Docx2txtLoader,
)


SUPPORTED_EXTENSIONS = {".txt", ".md", ".pdf", ".docx"}


def create_file_loader(file_path: str | Path) -> BaseLoader:
    path = Path(file_path)

    extension = path.suffix.lower()

    if extension in {".txt", ".md"}:
        return TextLoader(str(path), encoding="utf-8")

    elif extension == ".pdf":
        return PyMuPDFLoader(str(path), mode="page")

    elif extension == ".docx":
        return Docx2txtLoader(str(path))

    else:
        raise ValueError(f"Unsupported file format: {extension}")


def load_file(file_path: str | Path) -> list[Document]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not path.is_file():
        raise ValueError(f"Expected a file, got: {path}")

    loader = create_file_loader(path)

    return loader.load()


class MultiFormatFileLoader(BaseLoader):

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def lazy_load(self) -> Iterator[Document]:

        if self.file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            warnings.warn(
                f"Skipping unsupported file: {self.file_path}",
                stacklevel=2,
            )
            return

        loader = create_file_loader(self.file_path)

        yield from loader.lazy_load()


def load_directory(directory_path: str | Path) -> list[Document]:

    path = Path(directory_path)

    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {path}")

    if not path.is_dir():
        raise NotADirectoryError(f"Expected a directory: {path}")

    loader = DirectoryLoader(
        path=str(path),
        loader_cls=MultiFormatFileLoader,
        recursive=True,
        silent_errors=False,
    )

    return loader.load()
