from .base import VectorStore
from langchain_community.vectorstores import FAISS

class FaissVectorStore(VectorStore):
    def __init__(self, embedding_model):
        self.embedding_model = embedding_model
        self.store=None

    def build(self, documents):
        self.store = FAISS.from_documents(documents, self.embedding_model)

    def save(self, path):
        self.store.save_local(path)

    def load(self,path):
        self.store = FAISS.load_local(path, self.embedding_model, allow_dangerous_deserialization=True)

    def search(self, query, k):
        return self.store.similarity_search(query,k)
    
    def as_retriever(self):
        return self.store.as_retriever()