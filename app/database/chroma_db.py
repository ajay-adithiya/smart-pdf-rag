import chromadb

from app.config.settings import (
    CHROMA_PATH,
    COLLECTION_NAME
)


class ChromaDB:
    """
    Handles all interactions with ChromaDB.
    """

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=CHROMA_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    def store_embeddings(self, chunks, embeddings):

        ids = [str(i) for i in range(len(chunks))]

        existing = self.collection.get()

        if existing["ids"]:
            self.collection.delete(ids=existing["ids"])

        self.collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings.tolist()
        )

    def get_collection(self):

        return self.collection