"""
FastAPI application entry point.

This file starts the API server and registers all routes.
"""

from fastapi import FastAPI
from api import upload_doc, ask_question

# Create FastAPI app
app = FastAPI(
    title="Document RAG API",
    description="Upload documents and ask questions about them",
    version="1.0"
)

# Register API routes
app.include_router(upload_doc.router)
app.include_router(ask_question.router)