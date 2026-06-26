from langgraph.graph import StateGraph, START, END
from src.state import ApplicationState
from src.nodes.match_job import match_job_node
from src.nodes.tailor_content import tailor_content_node
from src.nodes.apply_job import apply_job_node

def route_after_matching(state: ApplicationState) -> str:
    """
    Conditional router function.
    Reads 'is_match' from the state and returns the next destination.
    """
    if state.get("is_match") is True:
        return "tailor_content"
    return END

def create_graph():
    # 1. Initialize StateGraph with our TypedDict schema
    builder = StateGraph(ApplicationState)
    
    # 2. Register Nodes
    builder.add_node("match_job", match_job_node)
    builder.add_node("tailor_content", tailor_content_node)
    builder.add_node("apply_job", apply_job_node)
    
    # 3. Define Flow Logic (Edges)
    # Start -> Match Job
    builder.add_edge(START, "match_job")
    
    # Match Job -> Tailor Content (if matched) OR -> END (if skipped)
    builder.add_conditional_edges(
        "match_job",
        route_after_matching,
        {
            "tailor_content": "tailor_content",
            END: END
        }
    )
    
    # Tailor Content -> Apply Job
    builder.add_edge("tailor_content", "apply_job")
    
    # Apply Job -> END
    builder.add_edge("apply_job", END)
    
    # 4. Compile the graph
    return builder.compile()
