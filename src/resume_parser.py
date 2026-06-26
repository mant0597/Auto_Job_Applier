import os
from typing import List
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def parse_pdf(file_path: str) -> str:
    """
    Extracts raw text content page-by-page from a PDF file.
    
    Args:
        file_path (str): Absolute path to the PDF resume.
        
    Returns:
        str: Extracted raw text.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Resume file not found at path: {file_path}")
        
    print(f"[Parser] Reading PDF file: {file_path}")
    reader = PdfReader(file_path)
    text_content = []
    
    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            text_content.append(page_text)
            
    print(f"[Parser] Extracted text from {len(reader.pages)} page(s).")
    return "\n\n".join(text_content)

def chunk_text(text: str, chunk_size: int = 400, chunk_overlap: int = 50) -> List[str]:
    """
    Splits continuous text into smaller overlapping chunks based on sentence boundaries.
    
    Args:
        text (str): Raw input text.
        chunk_size (int): Max character length of each chunk.
        chunk_overlap (int): Number of overlapping characters between chunks.
        
    Returns:
        List[str]: List of text chunks.
    """
    print(f"[Chunder] Chunking text (size={chunk_size}, overlap={chunk_overlap})...")
    
    # We use double newlines (paragraphs), single newlines, commas, and spaces as separators.
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ", ", " ", ""]
    )
    
    chunks = splitter.split_text(text)
    print(f"[Chunder] Generated {len(chunks)} text chunks.")
    return chunks
