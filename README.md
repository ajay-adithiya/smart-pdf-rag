# Smart PDF RAG

A Retrieval-Augmented Generation (RAG) application built in Python that enables users to ask natural language questions about a PDF document. The application extracts text from a PDF, generates vector embeddings, stores them in ChromaDB, retrieves the most relevant context, and uses a locally hosted Ollama model to generate accurate answers.

---

## Features

* Extracts text from PDF documents
* Splits documents into semantic chunks
* Generates embeddings using Sentence Transformers
* Stores embeddings in ChromaDB
* Performs semantic similarity search
* Uses Ollama (Qwen3) for answer generation
* Interactive command-line interface
* Modular architecture following separation of concerns

---

## Architecture

```text
PDF Document
      │
      ▼
PDF Loader
      │
      ▼
Chunk Service
      │
      ▼
Embedding Service
      │
      ▼
ChromaDB
      │
      ▼
Retrieval Service
      │
      ▼
Prompt Builder
      │
      ▼
Ollama (Qwen3)
      │
      ▼
Generated Answer
```

---

## Project Structure

```text
smart-pdf-rag/
│
├── app/
│   ├── config/
│   ├── database/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── documents/
│
├── tests/
│
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── .env.example
```

---

## Technologies Used

* Python
* ChromaDB
* Sentence Transformers
* Ollama
* Qwen3
* PyPDF
* LangChain Text Splitters
* NumPy

---

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required packages.

```bash
pip install -r requirements.txt
```

4. Install Ollama and download the Qwen3 model.

```bash
ollama pull qwen3
```

5. Place the PDF inside the `documents` folder.

---

## Running the Project

Start the application:

```bash
python -m app.main
```

Choose:

* **1** – Index the PDF
* **2** – Start chatting with the document
* **3** – Exit

---

## Example

```text
You: How many annual leave days are allowed?

Assistant:
The employee handbook states that every employee is allowed 20 days of paid annual leave each calendar year.
```

---

## Future Enhancements

* Web interface using FastAPI or Streamlit
* Support for multiple PDF documents
* Metadata filtering
* Conversation history
* Hybrid search
* Docker support
* Automated tests

---

## Learning Outcomes

This project demonstrates practical implementation of:

* Retrieval-Augmented Generation (RAG)
* Vector databases
* Semantic search
* Embedding models
* Local LLM integration
* Modular Python application design

---

## Author

**Ajay Adithiya**
