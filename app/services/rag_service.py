from app.services.embedding_service import EmbeddingService
from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService
from app.utils.prompt_builder import PromptBuilder
from app.database.chroma_db import ChromaDB


class RAGService:
    """
    Coordinates the complete RAG pipeline.
    """

    def __init__(self):

        self.embedding_service = EmbeddingService()

        chroma_db = ChromaDB()

        self.retrieval_service = RetrievalService(
            chroma_db.get_collection()
        )

        self.llm_service = LLMService()

    def ask(self, question: str) -> str:

        question_embedding = (
            self.embedding_service.create_question_embedding(question)
        )

        chunks = self.retrieval_service.retrieve(
            question_embedding
        )

        prompt = PromptBuilder.build(
            question,
            chunks
        )

        answer = self.llm_service.generate_answer(
            prompt
        )

        return answer