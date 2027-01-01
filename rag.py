from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama

DB_PATH = "chroma_db"

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

llm = ChatOllama(
    model="qwen3:4b"
)

def create_vector_db(pdf_path):

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=DB_PATH
    )

    return db

def ask_question(question):

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_model
    )

    docs = db.similarity_search(
        question,
        k=3
    )

    context = ""

    sources = []

    for doc in docs:

        context += doc.page_content + "\n\n"

        page = doc.metadata.get("page", "Unknown")

        source = doc.metadata.get("source", "")

        sources.append(
            f"{source} (Page {page+1})"
        )

    prompt = f"""
You are a Civil Engineering AI Assistant.

Answer ONLY using the context below.

If the answer isn't in the context,
say "I couldn't find that information."

Context:

{context}

Question:

{question}
"""

    response = llm.invoke(prompt)

    return response.content, sources