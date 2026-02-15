from abc import ABC, abstractmethod

class VectorStore(ABC):

    def build(self,documents):
        pass

    def save(self,path):
        pass

    def load(self, path):
        pass

    def search(self, query, k):
        pass


