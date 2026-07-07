import ollama

from app.config.settings import LLM_MODEL


class LLMService:
    """
    Handles communication with the local Ollama model.
    """

    def __init__(self):

        self.model = LLM_MODEL

    def generate_answer(self, prompt: str) -> str:

        response = ollama.chat(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]