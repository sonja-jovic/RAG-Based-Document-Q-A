"""
Upload endpoint.

Allows users to upload a document which is then ingested
into the vector database.
"""

import shutil
from fastapi import APIRouter, UploadFile, File

from core.config import TEMP_DIR
from core.config import CHROMA_DB_DIR
from services.ingest import ingest_document
from models.schemas import UploadResponse

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    """
    Uploads a document and processes it for RAG.
    """

    # Delete previous vector database if it exists
    if CHROMA_DB_DIR.exists():
        shutil.rmtree(CHROMA_DB_DIR)

    # Save file to temp directory
    file_path = TEMP_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run ingestion pipeline
    ingest_document(str(file_path))

    return UploadResponse(
        message="Document uploaded and processed successfully"
    )