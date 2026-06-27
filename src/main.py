from dotenv import load_dotenv
# Load environment variables from private .env file
load_dotenv()

from src.graph import create_graph
from src.state import ApplicationState

def run_job_application_pipeline(job_url: str, required_skills: list):
    """
    Executes the job application graph.
    """
    print(f"\n=== Starting Pipeline for: {job_url} ===")
    
    # 1. Instantiate the compiled graph
    app = create_graph()
    
    # 2. Define the initial state input
    initial_state: ApplicationState = {
        "job_url": job_url,
        "job_details": {
            "title": "Software Engineer",
            "skills": required_skills
        },
        "is_match": None,
        "tailored_resume_path": None,
        "answers": None,
        "status": "discovered"
    }
    
    # 3. Stream the execution events
    for event in app.stream(initial_state):
        for node_name, state_update in event.items():
            print(f"-> Node '{node_name}' finished. State updates: {state_update}\n")

if __name__ == "__main__":
    # Test Case 1: Matching Job (contains 'Python')
    # Expected Flow: match_job -> tailor_content -> apply_job -> END
    run_job_application_pipeline(
        job_url="https://jobs.example.com/python-dev",
        required_skills=["Python", "LangChain", "SQL"]
    )
    
    # Test Case 2: Non-matching Job (does NOT contain 'Python')
    # Expected Flow: match_job -> END (skips applying)
    run_job_application_pipeline(
        job_url="https://jobs.example.com/java-dev",
        required_skills=["Java", "Spring Boot", "AWS"]
    )
