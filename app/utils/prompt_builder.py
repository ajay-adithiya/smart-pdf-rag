class PromptBuilder:

    @staticmethod
    def build(question, chunks):

        context = "\n\n".join(chunks)

        return f"""
You are an AI assistant for an employee handbook.

Use ONLY the supplied context.

If the answer is not explicitly contained in the context, reply exactly:

I couldn't find that information in the employee handbook.

Do not guess.
Do not use outside knowledge.

Context:
{context}

Question:
{question}

Answer:
""".strip()