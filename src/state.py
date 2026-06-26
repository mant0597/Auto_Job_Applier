from typing import TypedDict, Optional, Any, Dict

class ApplicationState(TypedDict):
    """
    Represents the state of a single job application execution flow.
    """
    job_url: str
    job_details: Optional[Dict[str, Any]]
    is_match: Optional[bool]
    tailored_resume_path: Optional[str]
    answers: Optional[Dict[str, str]]
    status: str
