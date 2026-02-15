class RetrievalService:

    def __init__(self, vector_store):
        self.vector_store = vector_store

    def search(self, query, k):
        return self.vector_store.search(query, k)