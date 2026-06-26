# AI Auto Job Applier Agent

A production-grade, stateful AI agent that automates finding, matching, and applying for jobs semantically. Built using **LangGraph**, **LangChain**, **ChromaDB**, and **Playwright**.

## Architecture Overview

The system operates as a stateful, cyclic workflow orchestrated by **LangGraph**:
1. **Resume Processing & RAG**: Extracted text from PDF resumes is parsed, recursively chunked into semantic elements, and indexed locally in a **Chroma Vector Database** using CPU embeddings.
2. **Job Match Assessment**: Queries the database for required skills from new job posts, calculates semantic similarity, and filters fit.
3. **Application Tailoring**: LLMs adapt resume and cover letter documents based on job details (mocked).
4. **Form Automation**: Interacts with job sites via browser automation (mocked).

## Directory Structure

```text
├── src/
│   ├── nodes/
│   │   ├── apply_job.py      # Browser automation stage
│   │   ├── match_job.py      # Semantic skill matching logic
│   │   └── tailor_content.py  # AI response customization
│   ├── graph.py              # LangGraph compilation & routing rules
│   ├── main.py               # Local execution entrypoint
│   ├── resume_parser.py      # PDF parsing and character chunking
│   ├── state.py              # TypedDict state structure
│   └── vector_store.py       # Chroma database embeddings manager
├── requirements.txt          # Python package requirements
├── .gitignore                # Git exclusions
└── README.md                 # Project documentation
```

## Setup & Ingestion

1. **Create and Activate Virtual Environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1   # Windows
   source .venv/bin/activate     # macOS/Linux
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Ingest Your Resume**:
   Place your resume in the project root as `resume.pdf` (if missing, a mock resume will be generated for testing) and run:
   ```bash
   python -m src.setup_resume
   ```

## Running the Pipeline

To execute the local orchestrator and verify routing behavior:
```bash
python -m src.main
```
