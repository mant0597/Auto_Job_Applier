from typing import Dict, Any
from src.state import ApplicationState

def apply_job_node(state: ApplicationState) -> Dict[str, Any]:
    """
    Simulates applying for the job using browser automation (Playwright).
    In production, this would open Playwright, fill the form, and upload documents.
    """
    print("[Node: Apply Job] Navigating to form and submitting application...")
    print(f"  Using resume: {state.get('tailored_resume_path')}")
    print(f"  Submitting answers: {state.get('answers')}")
    
    # Simulate successful application submission
    print("[Node: Apply Job] Application submitted successfully!")
    return {
        "status": "applied"
    }
