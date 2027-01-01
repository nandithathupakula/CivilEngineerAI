import os
import shutil

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DB_PATH = "chroma_db"

embedding = OllamaEmbeddings(
    model="nomic-embed-text"
)


def clear_database():
    """Delete the existing vector database."""
    if os.path.exists(DB_PATH):
        shutil.rmtree(DB_PATH)


def build_database(pdf_paths):
    """
    Create a Chroma vector database from one or more PDFs.
    """

    documents = []

    for pdf in pdf_paths:

        loader = PyPDFLoader(pdf)

        docs = loader.load()

        documents.extend(docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding,
        persist_directory=DB_PATH
    )

    return db


def load_database():

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding
    )

    return db


def search_documents(question, k=4):

    db = load_database()

    results = db.similarity_search(
        question,
        k=k
    )

    return results