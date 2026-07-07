from app.config.settings import PDF_PATH

from app.services.pdf_loader import PDFLoader
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService

from app.database.chroma_db import ChromaDB

from app.utils.prompt_builder import PromptBuilder


def index_documents():

    print("\nIndexing Employee Handbook...\n")

    pdf_loader = PDFLoader()
    chunk_service = ChunkService()
    embedding_service = EmbeddingService()
    chroma_db = ChromaDB()

    pdf_text = pdf_loader.load_pdf(PDF_PATH)

    chunks = chunk_service.create_chunks(pdf_text)

    embeddings = embedding_service.create_embeddings(chunks)

    chroma_db.store_embeddings(chunks, embeddings)

    print(f"Successfully indexed {len(chunks)} chunks.")


def chat():

    embedding_service = EmbeddingService()

    chroma_db = ChromaDB()

    retrieval_service = RetrievalService(
        chroma_db.get_collection()
    )

    llm_service = LLMService()

    print("\nChat Started")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        question_embedding = (
            embedding_service.create_question_embedding(question)
        )

        chunks = retrieval_service.retrieve(
            question_embedding
        )

        prompt = PromptBuilder.build(
            question,
            chunks
        )

        answer = llm_service.generate_answer(
            prompt
        )

        print("\nAssistant:\n")

        print(answer)

        print()

        print("\nRetrieved Context:\n")

        for i, chunk in enumerate(chunks, start=1):
            print(f"Chunk {i}")
            print("-" * 40)
            print(chunk)
            print()

def main():

    print("\n========== SMART PDF RAG ==========\n")

    while True:

        print("1. Index PDF")
        print("2. Chat")
        print("3. Exit")

        choice = input("\nChoose: ")

        if choice == "1":

            index_documents()

        elif choice == "2":

            chat()

        elif choice == "3":

            print("\nGoodbye!")

            break

        else:

            print("\nInvalid choice\n")


if __name__ == "__main__":

    main()