"""
Pydantic schemas define the structure of API requests and responses.
FastAPI automatically validates incoming data using these.
"""

from pydantic import BaseModel


class AskRequest(BaseModel):
    """
    Request body for /ask endpoint.
    """
    question: str


class AskResponse(BaseModel):
    """
    Response returned by /ask endpoint.
    """
    answer: str


class UploadResponse(BaseModel):
    """
    Response returned by /upload endpoint.
    """
    message: str