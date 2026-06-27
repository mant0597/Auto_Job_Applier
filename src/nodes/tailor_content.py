import json
import re
from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_groq import ChatGroq
from src.state import ApplicationState
from src.vector_store import VectorStoreManager

def tailor_content_node(state: ApplicationState) -> Dict[str, Any]:
    """
    Tailors the application cover letter and answers using Groq's Llama 3 model
    and matching resume context from ChromaDB.
    """
    print("[Node: Tailor Content] Tailoring application content using Llama 3...")
    
    job_details = state.get("job_details") or {}
    job_title = job_details.get("title", "Software Engineer")
    skills = job_details.get("skills", [])
    
    # 1. Query the vector store for context matching the job requirements
    store = VectorStoreManager()
    context_chunks = []
    
    # Query for the job title itself to fetch relevant overall roles
    title_matches = store.query_resume(job_title, k=2)
    for doc, score in title_matches:
        context_chunks.append(doc.page_content)
        
    # Query for each required skill to fetch specific bullet achievements
    for skill in skills:
        skill_matches = store.query_resume(skill, k=1)
        for doc, score in skill_matches:
            if doc.page_content not in context_chunks:
                context_chunks.append(doc.page_content)
                
    resume_context = "\n\n---\n\n".join(context_chunks)
    
    # 2. Build our structured prompt messages
    system_instruction = (
        "You are an expert job application assistant. Your goal is to write a highly tailored cover letter "
        "and a structured response to the question: 'Why do you want to work here?' based on the candidate's resume.\n\n"
        "Rules:\n"
        "1. Ground all answers STRICTLY in the provided Resume Context. Do not hallucinate or invent new skills/roles.\n"
        "2. Keep the tone professional, persuasive, and clear.\n"
        "3. Output your response ONLY as a raw JSON object with two keys: 'cover_letter' and 'why_us'. "
        "Do not include any markdown wrappers (like ```json), preamble, or conversational notes outside of the JSON block."
    )
    
    human_input = f"""
    Resume Context:
    {resume_context}
    
    Job Listing:
    Title: {job_title}
    Required Skills: {', '.join(skills)}
    """
    
    messages = [
        SystemMessage(content=system_instruction),
        HumanMessage(content=human_input)
    ]
    
    # 3. Call Groq
    # We use llama-3.3-7b-versatile, set temperature to 0.2 for deterministic JSON structures
    try:
        llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)
        response = llm.invoke(messages)
        content = response.content.strip()
        
        # Strip markdown json blocks if the model included them despite instructions
        if content.startswith("```"):
            content = re.sub(r"^```(?:json)?\n", "", content)
            content = re.sub(r"\n```$", "", content)
            content = content.strip()
            
        parsed_answers = json.loads(content)
        cover_letter = parsed_answers.get("cover_letter", "")
        why_us = parsed_answers.get("why_us", "")
        
    except Exception as e:
        print(f"[Node: Tailor Content] Error calling Groq LLM: {e}")
        # Fallback to default mock answers
        cover_letter = "Dear Hiring Manager, I am writing to express my interest in the position."
        why_us = "I am interested in this position because my background matches the required skills."
        
    # Store answers inside state
    answers = {
        "cover_letter": cover_letter,
        "why_us": why_us,
        "years_experience": "3" # Placeholder
    }
    
    # Simulate saving tailored pdf (mocked path)
    tailored_resume = "/path/to/tailored_resume.pdf"
    
    print("[Node: Tailor Content] Content tailoring completed.")
    return {
        "tailored_resume_path": tailored_resume,
        "answers": answers,
        "status": "tailored"
    }

