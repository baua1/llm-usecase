from config import config


from loader.pdf_loader import PdfLoader
from processing.chunk_text import ChunkText
from embeddings.huggingface_embedding import HuggingFaceEmbedding
from vectorstores.faiss_store import FaissVectorStore

from services.ingestion_service import IngestionService
from services.retrieval_service import RetrievalService
# from services.qa_service import QAService


def ingest_pipeline():
    loader = PdfLoader(config.config.PDF_PATH)
    chunker = ChunkText(config.config.CHUNK_SIZE, config.config.CHUNK_OVERLAP)

    embedding = HuggingFaceEmbedding(config.config.EMBEDDING_MODEL).get_model()
    vector_store = FaissVectorStore(embedding)

    ingestion = IngestionService(loader, chunker, vector_store)
    ingestion.ingest(config.config.FAISS_INDEX_PATH)


def semantic_search():
    embedding = HuggingFaceEmbedding(config.config.EMBEDDING_MODEL).get_model()
    vector_store = FaissVectorStore(embedding)
    vector_store.load(config.config.FAISS_INDEX_PATH)

    retrieval = RetrievalService(vector_store)


if __name__ == "__main__":
        ingest_pipeline()
