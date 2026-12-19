from src.agents.knowledge_agent import KnowledgeAgent


agent = KnowledgeAgent()

file_path = "data/documents/sample_ai_research.txt"

# Process document
chunks = agent.process_document(
    file_path,
    chunk_size=50,
    overlap=10
)

print("\n========== AEGIS KNOWLEDGE AGENT TEST ==========")

print("\nDocument:", file_path)

print("\nTotal Chunks:", len(chunks))

for chunk in chunks:

    print(f"\nChunk ID: {chunk['chunk_id']}")
    print("Source:", chunk["source"])
    print("Content:", chunk["content"])

print("\nDocument loading and chunking completed successfully!")