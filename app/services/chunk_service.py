from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config.settings import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


class ChunkService:
    """
    Splits long text into smaller chunks.
    """

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

    def create_chunks(self, text: str):

        return self.splitter.split_text(text)