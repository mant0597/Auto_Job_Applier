import os
from src.resume_parser import parse_pdf, chunk_text
from src.vector_store import VectorStoreManager

def generate_mock_resume_pdf(filename: str):
    """
    Generates a minimal valid PDF containing mock resume text.
    This enables immediate testing of document parsing and vector ingestion.
    """
    print(f"[Setup] Generating mock resume PDF: {filename}...")
    pdf_bytes = (
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n"
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /Resources << /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> >> >> /MediaBox [0 0 612 792] /Contents 4 0 R >>\nendobj\n"
        b"4 0 obj\n<< /Length 200 >>\nstream\n"
        b"BT\n/F1 12 Tf\n72 712 Td\n(John Doe - Senior Software Engineer) Tj\n"
        b"0 -18 Td\n(Experience: 5 years building scalable web services and databases.) Tj\n"
        b"0 -18 Td\n(Developed core backend systems using Python, FastAPI, and Postgres.) Tj\n"
        b"0 -18 Td\n(Implemented microservices using Spring Boot and Apache Kafka.) Tj\n"
        b"0 -18 Td\n(Skills: Python, LangGraph, LangChain, Kafka, Spring Boot, Java, SQL, Playwright.) Tj\n"
        b"ET\nendstream\nendobj\n"
        b"xref\n0 5\n0000000000 65535 f\n0000000009 00000 n\n0000000056 00000 n\n0000000111 00000 n\n0000000282 00000 n\n"
        b"trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n531\n%%EOF\n"
    )
    
    with open(filename, "wb") as f:
        f.write(pdf_bytes)
    print(f"[Setup] Mock resume PDF generated successfully.")

def main():
    resume_path = "resume.pdf"
    
    # Generate mock resume if none exists in root folder
    if not os.path.exists(resume_path):
        generate_mock_resume_pdf(resume_path)
        
    print("[Setup] Starting resume parsing and indexing pipeline...")
    
    # 1. Parse PDF Text
    raw_text = parse_pdf(resume_path)
    
    # 2. Split text recursively (using small chunk size to isolate list items)
    chunks = chunk_text(raw_text, chunk_size=80, chunk_overlap=0)
    
    # 3. Embed and store in Chroma
    store_manager = VectorStoreManager()
    store_manager.index_resume_chunks(chunks)
    
    print("\n[Setup] SUCCESS! Vector store has been initialized with the resume.")

if __name__ == "__main__":
    main()
