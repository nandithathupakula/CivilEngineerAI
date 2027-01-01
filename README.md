# CivilEngineerAI

An AI-powered assistant designed to help civil engineering professionals interact with technical documents and retrieve relevant information using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

## Features

- Upload and process PDF documents.
- Extract and organize document content.
- Generate embeddings and store them in a vector database.
- Ask questions about uploaded documents.
- Retrieve relevant context and generate AI-powered responses.
- Interactive interface built with Streamlit.

## Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **AI Framework:** LangChain
- **LLM Integration:** Ollama
- **Vector Database:** ChromaDB
- **Embeddings:** Sentence Transformers
- **PDF Processing:** PyPDF

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/nandithathupakula/CivilEngineerAI.git
cd CivilEngineerAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

Ensure Ollama is installed and the required model is available, then run:

```bash
streamlit run app.py
```

## Project Status

Currently under development. Future improvements include enhanced document processing, scalable retrieval, improved AI response quality, and cloud deployment.

## License

This project is currently maintained as a private development project.
