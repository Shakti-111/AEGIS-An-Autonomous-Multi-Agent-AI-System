from src.orchestrator.state import AEGISState


class PlanningAgent:
    """
    Planning Agent responsible for converting
    user queries into actionable execution plans.
    """

    def create_plan(self, user_query: str) -> list[str]:

        if not user_query.strip():
            raise ValueError("User query cannot be empty.")

        query = user_query.lower()

        # Base execution plan
        plan = [
            "Understand the user's objective and requirements.",
            "Identify the main research questions and subtasks.",
            "Determine relevant information sources.",
            "Collect relevant information and supporting evidence."
        ]

        # Comparison-related tasks
        if any(word in query for word in ["compare", "comparison", "versus", "vs"]):

            plan.extend([
                "Identify the alternatives that need comparison.",
                "Compare their features, capabilities, and limitations.",
                "Evaluate their suitability for the intended use case."
            ])

        # Data-analysis-related tasks
        if any(word in query for word in ["data", "dataset", "analysis", "csv"]):

            plan.extend([
                "Inspect the available dataset and its structure.",
                "Perform relevant data analysis.",
                "Identify important patterns and findings."
            ])

        # Research-related tasks
        if any(word in query for word in ["research", "study", "investigate"]):

            plan.extend([
                "Examine the collected research findings.",
                "Identify knowledge gaps and conflicting information."
            ])

        # Final tasks
        plan.extend([
            "Verify important findings against available evidence.",
            "Organize the results into a structured report."
        ])

        return plan


def run_planning_agent(state: AEGISState) -> AEGISState:
    """
    Executes the Planning Agent using AEGIS shared state.
    """

    agent = PlanningAgent()

    execution_plan = agent.create_plan(state["user_query"])

    state["execution_plan"] = execution_plan

    return state