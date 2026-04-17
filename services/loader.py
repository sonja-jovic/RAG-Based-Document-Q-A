"""
Document loading service.

Responsible for reading documents from disk and converting them
into text that can be processed by the RAG pipeline.
"""

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_document(file_path: str):
    """
    Loads a document depending on its type.

    Supports:
    - PDF
    - TXT
    """

    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)

    elif file_path.endswith(".txt"):
        loader = TextLoader(file_path)

    else:
        raise ValueError("Unsupported file type")

    # Returns a list of LangChain Document objects
    documents = loader.load()

    return documents