from src.orchestrator.state import create_initial_state
from src.agents.research_agent import run_research_agent


query = "Artificial Intelligence frameworks"

# Initialize shared state
state = create_initial_state(query)

# Execute Research Agent
state = run_research_agent(state)

print("\n========== AEGIS RESEARCH AGENT TEST ==========")

print("\nUser Query:")
print(state["user_query"])

print("\nResearch Results:")

for index, result in enumerate(
    state["research_results"], start=1
):
    print(f"\n{index}. {result['title']}")
    print("Content:", result["content"][:300])
    print("Source:", result["source"])

print("\nTotal Research Results:",
      len(state["research_results"]))

print("\nResearch Agent executed successfully!")