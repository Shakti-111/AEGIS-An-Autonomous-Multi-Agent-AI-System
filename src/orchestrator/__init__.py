from typing import TypedDict, Literal, Any
from uuid import uuid4


class AEGISState(TypedDict, total=False):
    """
    Shared state used by all AEGIS agents.
    """

    # Task information
    task_id: str
    user_query: str

    # Planning
    execution_plan: list[str]

    # Agent outputs
    research_results: list[dict[str, Any]]
    retrieved_context: list[dict[str, Any]]
    analysis_results: dict[str, Any]
    critical_findings: list[str]
    verification_results: list[dict[str, Any]]

    # Final output
    final_report: str

    # Execution management
    execution_status: Literal[
        "pending",
        "running",
        "completed",
        "failed"
    ]

    errors: list[str]


def create_initial_state(user_query: str) -> AEGISState:
    """
    Creates the initial shared state for a new AEGIS task.
    """

    if not user_query.strip():
        raise ValueError("User query cannot be empty.")

    return {
        "task_id": str(uuid4()),
        "user_query": user_query,
        "execution_plan": [],
        "research_results": [],
        "retrieved_context": [],
        "analysis_results": {},
        "critical_findings": [],
        "verification_results": [],
        "final_report": "",
        "execution_status": "pending",
        "errors": []
    }