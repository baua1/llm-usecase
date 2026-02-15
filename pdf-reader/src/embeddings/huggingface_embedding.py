from langchain_community.embeddings import HuggingFaceEmbeddings
from .base import EmbeddingModel


class HuggingFaceEmbedding(EmbeddingModel):

    def __init__(self, model_name):
        self.model_name = model_name

    def get_model(self):
        return HuggingFaceEmbeddings(model_name = self.model_name)