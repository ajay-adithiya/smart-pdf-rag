from sentence_transformers import SentenceTransformer

from app.config.settings import EMBEDDING_MODEL


class EmbeddingService:
    """
    Creates embeddings for documents
    and user questions.
    """

    def __init__(self):

        self.model = SentenceTransformer(
            EMBEDDING_MODEL
        )

    def create_embeddings(self, chunks):

        return self.model.encode(chunks)

    def create_question_embedding(self, question):

        return self.model.encode(question)