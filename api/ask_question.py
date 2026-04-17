"""
Ask endpoint.

Handles user questions and returns answers based
on retrieved document context.
"""

from fastapi import APIRouter

from models.schemas import AskRequest, AskResponse
from services.retriever import retrieve_chunks
from services.llm import generate_answer

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    """
    Accepts a user question and returns an answer
    based on document context.
    """

    # Retrieve relevant chunks from vector DB
    docs = retrieve_chunks(request.question)

    # Generate grounded answer
    answer = generate_answer(request.question, docs)

    return AskResponse(answer=answer)