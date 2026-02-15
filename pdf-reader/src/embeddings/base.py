from abc import ABC, abstractmethod

class EmbeddingModel(ABC):

    @abstractmethod
    def get_model(self):
        pass