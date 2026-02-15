class IngestionService:

    def __init__(self, loader, chunker, vector_store):

        self.loader = loader
        self.chunker = chunker
        self.vector_store = vector_store


    def ingest(self,save_path):

        print("Loading documents...")
        docs = self.loader.load()

        print("Chunking...")
        chunks = self.chunker.split(docs)

        print("Building vector index...")
        self.vector_store.build(chunks)

        print("Saving index...")
        self.vector_store.save(save_path)

        print(" Ingestion complete")
