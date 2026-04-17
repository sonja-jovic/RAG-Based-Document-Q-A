"""
Configuration file.

Central place to store paths and settings used across the project.
"""

from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Temp folder for uploaded documents
TEMP_DIR = BASE_DIR / "temp"

# Chroma database folder
CHROMA_DB_DIR = BASE_DIR / "chroma_db"

# Ensure directories exist
TEMP_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)

# Chunk settings for text splitting
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100