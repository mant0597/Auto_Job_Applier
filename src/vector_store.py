import os
from typing import List, Tuple
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# Absolute paths to persist DB data locally in workspace
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, ".chroma_db")
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

class VectorStoreManager:
    """
    Manages the local Chroma vector database, handling embeddings generation and query retrievals.
    """
    
    def __init__(self):
        print(f"[VectorStore] Loading embedding model: {EMBEDDING_MODEL} (runs locally on CPU)...")
        # Initialize sentence-transformer embeddings using local CPU execution
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'}
        )
        self._db = None

    def _get_db(self) -> Chroma:
        """
        Lazily loads and returns the Chroma database instance.
        """
        if self._db is None:
            os.makedirs(DB_DIR, exist_ok=True)
            self._db = Chroma(
                persist_directory=DB_DIR,
                embedding_function=self.embeddings,
                collection_name="resume_collection",
                collection_metadata={"hnsw:space": "cosine"}
            )
        return self._db

    def index_resume_chunks(self, chunks: List[str]):
        """
        Deletes existing indexed collections to prevent duplication, then indexes new text chunks.
        
        Args:
            chunks (List[str]): List of parsed text chunks to embed and store.
        """
        db = self._get_db()
        print(f"[VectorStore] Resetting collection and indexing {len(chunks)} chunks...")
        
        # Reset collection to prevent stacking duplicate records across setup runs
        try:
            db.delete_collection()
        except Exception as e:
            print(f"[VectorStore] Warning during reset: {e}")
            
        # Re-initialize collection
        self._db = Chroma(
            persist_directory=DB_DIR,
            embedding_function=self.embeddings,
            collection_name="resume_collection",
            collection_metadata={"hnsw:space": "cosine"}
        )
        db = self._db
        
        # Add texts
        db.add_texts(texts=chunks)
        print("[VectorStore] Ingestion completed. Vector indices saved locally.")

    def query_resume(self, query: str, k: int = 3) -> List[Tuple[Document, float]]:
        """
        Searches the database for chunks semantically related to the query.
        
        Args:
            query (str): Search keyword or job description requirement.
            k (int): Number of top matches to return.
            
        Returns:
            List[Tuple[Document, float]]: List of tuples containing matching document chunks and relevance scores.
        """
        db = self._get_db()
        print(f"[VectorStore] Querying database: '{query}' (k={k})...")
        
        # similarity_search_with_relevance_scores normalizes scores (higher is better, typical range 0 to 1)
        results = db.similarity_search_with_relevance_scores(query, k=k)
        return results
