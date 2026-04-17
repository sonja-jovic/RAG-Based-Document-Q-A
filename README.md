**SUMMARY**

This project is a RAG-based pipeline that allows you to upload a PDF or TXT document and ask questions about it.

**RUN LOCALLY**

Run the following instructions to run this project locally:
1. Navigate to the project folder on PowerShell or a VSCode terminal.
2. This project requires Python 3.11; run python --version to verify.
3. python -m venv venv
4. Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
5. venv\Scripts\activate
6. pip install -r requirements.txt
7. python -m uvicorn api.main:app --reload
8. The API will be available at: http://127.0.0.1:8000/docs
9. Use the POST /upload request to upload a PDF or TXT document.
10. Use the POST /ask request to ask questions about the document. Answers are based on the currently uploaded document.