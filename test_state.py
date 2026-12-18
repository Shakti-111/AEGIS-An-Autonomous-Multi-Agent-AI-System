from src.orchestrator.state import create_initial_state


query = "Compare three AI frameworks for research assistants."

state = create_initial_state(query)

print("\n========== AEGIS STATE TEST ==========")

print("Task ID:", state["task_id"])
print("User Query:", state["user_query"])
print("Execution Status:", state["execution_status"])

print("\nExecution Plan:", state["execution_plan"])
print("Research Results:", state["research_results"])
print("Verification Results:", state["verification_results"])

print("\nShared State initialized successfully!")