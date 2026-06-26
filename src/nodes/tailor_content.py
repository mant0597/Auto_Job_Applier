from typing import Dict, Any
from src.state import ApplicationState

def tailor_content_node(state: ApplicationState) -> Dict[str, Any]:
    """
    Simulates tailoring resume bullet points and cover letter.
    In production, this would call an LLM (e.g. Gemini) to adapt content.
    """
    print("[Node: Tailor Content] Tailoring application content for the job...")
    
    # Mocking tailored outputs
    tailored_resume = "/path/to/tailored_resume.pdf"
    answers = {
        "why_us": "I want to work here because I love Python and agentic workflows.",
        "years_experience": "3"
    }
    
    print("[Node: Tailor Content] Content tailoring completed.")
    return {
        "tailored_resume_path": tailored_resume,
        "answers": answers,
        "status": "tailored"
    }
