"""
Document ingestion pipeline.

This module:
1. Loads the document
2. Splits text into chunks
3. Creates embeddings
4. Stores them in Chroma vector database
"""

import shutil

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

from core.config import CHROMA_DB_DIR, CHUNK_SIZE, CHUNK_OVERLAP
from services.loader import load_document


def ingest_document(file_path: str):
    """
    Runs the full ingestion pipeline for a document.
    """

    # Load document text
    documents = load_document(file_path)

    # Split large text into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = text_splitter.split_documents(documents)

    # Create embedding model
    embedding_model = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # Delete previous DB so only latest document exists
    if CHROMA_DB_DIR.exists():
        shutil.rmtree(CHROMA_DB_DIR)

    # Store embeddings in Chroma
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=str(CHROMA_DB_DIR)
    )

    # Save DB to disk
    vectordb.persist()