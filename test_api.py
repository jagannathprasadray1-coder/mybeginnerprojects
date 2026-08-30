import requests
import os

# Test upload endpoint
upload_url = "http://localhost:8000/api/upload"
file_path = "uploads/optimized_resume.docx"

with open(file_path, "rb") as f:
    files = {"file": ("optimized_resume.docx", f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")}
    response = requests.post(upload_url, files=files)
    print("DOCX Upload Response:")
    print(response.status_code)
    print(response.json())

# Test candidate analyze endpoint
analyze_url = "http://localhost:8000/api/candidate/analyze"
jd_text = """
We are looking for a Senior Software Engineer with experience in:
- Python and JavaScript programming
- React framework for frontend development
- FastAPI or Django for backend
- PostgreSQL or MongoDB databases
- AWS cloud services
- Docker and Kubernetes for containerization
"""
print(f"\nJob Description:\n{jd_text}")

with open(file_path, "rb") as f:
    files = {"resume": ("optimized_resume.docx", f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")}
    data = {"jd_text": jd_text}
    response = requests.post(analyze_url, files=files, data=data)
    print("\nDOCX Analyze Response:")
    print(response.status_code)
    print(response.json())

# Test PDF version
file_path_pdf = "uploads/optimized_resume.pdf"
with open(file_path_pdf, "rb") as f:
    files = {"resume": ("optimized_resume.pdf", f, "application/pdf")}
    data = {"jd_text": jd_text}
    response = requests.post(analyze_url, files=files, data=data)
    print("\nPDF Analyze Response:")
    print(response.status_code)
    print(response.json())
