"""
Retriever service.

Responsible for querying the Chroma vector database
to find document chunks similar to the user's question.
"""

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

from core.config import CHROMA_DB_DIR


def retrieve_chunks(question: str, k: int = 3):
    """
    Returns top-k most relevant chunks for a question.
    """

    embedding_model = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectordb = Chroma(
        persist_directory=str(CHROMA_DB_DIR),
        embedding_function=embedding_model
    )

    retriever = vectordb.as_retriever(search_kwargs={"k": k})

    docs = retriever.invoke(question)

    return docs