"""Vector store for RAG-based search."""

from pathlib import Path
from typing import List, Optional

from config.settings import settings


class VectorStore:
    """FAISS-based vector store for semantic search."""

    def __init__(self):
        self.store_path = Path(settings.vectorstore_path)
        self.store_path.mkdir(parents=True, exist_ok=True)
        self._index = None
        self._documents: List[str] = []

    def add_documents(self, documents: List[str]) -> None:
        """Add documents to the vector store."""
        self._documents.extend(documents)
        try:
            from langchain_community.vectorstores import FAISS
            from langchain_community.embeddings import HuggingFaceEmbeddings

            embeddings = HuggingFaceEmbeddings(model_name=settings.embedding_model)
            if self._index is None:
                self._index = FAISS.from_texts(documents, embeddings)
            else:
                self._index.add_texts(documents)
            self._index.save_local(str(self.store_path))
        except Exception:
            pass  # Graceful fallback if embeddings not available

    def search(self, query: str, k: int = 5) -> List[str]:
        """Search for similar documents."""
        if self._index is None:
            self._load_index()
        if self._index is None:
            return [d for d in self._documents if query.lower() in d.lower()][:k]
        try:
            results = self._index.similarity_search(query, k=k)
            return [r.page_content for r in results]
        except Exception:
            return []

    def _load_index(self) -> None:
        try:
            from langchain_community.vectorstores import FAISS
            from langchain_community.embeddings import HuggingFaceEmbeddings

            embeddings = HuggingFaceEmbeddings(model_name=settings.embedding_model)
            index_path = self.store_path / "index.faiss"
            if index_path.exists():
                self._index = FAISS.load_local(
                    str(self.store_path), embeddings, allow_dangerous_deserialization=True
                )
        except Exception:
            pass


vector_store = VectorStore()
