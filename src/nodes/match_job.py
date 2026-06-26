from typing import Dict, Any
from src.state import ApplicationState
from src.vector_store import VectorStoreManager

# Threshold for similarity matching (scores range from 0 to 1)
MATCH_THRESHOLD = 0.28
MIN_REQUIRED_MATCH_RATIO = 0.70

def match_job_node(state: ApplicationState) -> Dict[str, Any]:
    """
    Evaluates whether the candidate matches the job description by checking 
    required skills against the candidate's resume vectors in ChromaDB.
    """
    print("[Node: Match Job] Evaluating job description match semantically...")
    
    job_details = state.get("job_details") or {}
    required_skills = job_details.get("skills", [])
    
    if not required_skills:
        print("[Node: Match Job] No skills listed in job details. Matching skipped.")
        return {"is_match": False, "status": "skipped"}
        
    # Initialize the vector store connection
    store = VectorStoreManager()
    matched_skills_count = 0
    
    print(f"[Node: Match Job] Checking {len(required_skills)} required skills...")
    for skill in required_skills:
        # Search the DB for top match (k=1)
        results = store.query_resume(skill, k=1)
        
        if results:
            doc, score = results[0]
            print(f"  Skill '{skill}' matched chunk with relevance score: {score:.4f}")
            # If score satisfies the threshold, increment matched count
            if score >= MATCH_THRESHOLD:
                matched_skills_count += 1
        else:
            print(f"  Skill '{skill}' had no matches in vector store.")
            
    # Calculate ratio of matched skills
    match_ratio = matched_skills_count / len(required_skills)
    is_match = match_ratio >= MIN_REQUIRED_MATCH_RATIO
    status = "matched" if is_match else "skipped"
    
    print(f"[Node: Match Job] Heuristic matching results:")
    print(f"  Matched {matched_skills_count}/{len(required_skills)} skills ({match_ratio*100:.1f}%)")
    print(f"  Decision: is_match={is_match}, status={status}")
    
    return {
        "is_match": is_match,
        "status": status
    }

