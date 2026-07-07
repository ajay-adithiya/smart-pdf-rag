from app.config.settings import TOP_K_RESULTS


class RetrievalService:
    """
    Retrieves the most relevant chunks
    from ChromaDB.
    """

    def __init__(self, collection):

        self.collection = collection

    def retrieve(self, question_embedding):

        results = self.collection.query(
            query_embeddings=[question_embedding.tolist()],
            n_results=TOP_K_RESULTS
        )

        return results["documents"][0]