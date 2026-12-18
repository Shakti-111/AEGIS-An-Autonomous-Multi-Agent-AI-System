from src.orchestrator.state import create_initial_state
from src.agents.planning_agent import run_planning_agent


query = "Compare three AI frameworks for research assistants."

# Initialize AEGIS state
state = create_initial_state(query)

# Execute Planning Agent
state = run_planning_agent(state)

print("\n========== AEGIS PLANNING AGENT TEST ==========")

print("\nUser Query:")
print(state["user_query"])

print("\nGenerated Execution Plan:")

for index, task in enumerate(state["execution_plan"], start=1):
    print(f"{index}. {task}")

print("\nPlanning Agent executed successfully!")