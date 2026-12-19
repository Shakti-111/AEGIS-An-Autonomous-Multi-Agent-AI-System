from src.agents.knowledge_agent import KnowledgeAgent


def main():

    agent = KnowledgeAgent()

    file_path = "data/documents/sample_ai_research.txt"

    # -----------------------------------------
    # STEP 1: DOCUMENT LOADING AND CHUNKING
    # -----------------------------------------

    print("\n========== AEGIS KNOWLEDGE AGENT ==========")

    print("\nStep 1: Loading and processing document...")

    chunks = agent.process_document(
        file_path,
        chunk_size=50,
        overlap=10
    )

    print("Document processed successfully!")

    print("Total Chunks:", len(chunks))

    # -----------------------------------------
    # STEP 2: EMBEDDING GENERATION
    # -----------------------------------------

    print("\nStep 2: Generating embeddings...")

    embedded_chunks = agent.generate_embeddings(chunks)

    print("\nEmbedding generation completed!")

    # -----------------------------------------
    # STEP 3: DISPLAY RESULTS
    # -----------------------------------------

    print("\n========== EMBEDDING RESULTS ==========")

    for chunk in embedded_chunks:

        print(f"\nChunk ID: {chunk['chunk_id']}")

        print("Source:", chunk["source"])

        print("Page:", chunk["page"])

        print(
            "Embedding Dimensions:",
            len(chunk["embedding"])
        )

        print(
            "First 5 Embedding Values:",
            chunk["embedding"][:5]
        )

    print("\nTotal Chunks:", len(embedded_chunks))

    print("\nAll embeddings generated successfully!")

    print("\n========================================")


if __name__ == "__main__":
    main()