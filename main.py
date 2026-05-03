from src.config import setup_env
setup_env()
import os
from src.retriever import retrieve_chunks
from src.generator import generate_answer

def main():
    print("--- 🚀 Sriram's RAG system is live ---")

    while True:
        user_query = input("\nAsk a question about Sriram (or type 'exit'): ")

        if user_query.lower() == 'exit':
            break

        # 1. SEARCH: Get the top matches from ChromaDB
        print("🔍 Searching resume database...")
        results = retrieve_chunks(user_query)

        # Extract the test chunks from the results
        # Results are usually in a nested list: results['documents][0]
        retrieved_chunks = results.get('documents', [[]])[0]
        retrieved_metas = results.get('metadatas', [[]])[0]
        distances = results.get('distances', [[]])[0]

        if not (len(retrieved_chunks) == len(retrieved_metas) == len(distances)):
            print("⚠️ mismatch in retrieval outputs")

        combined = list(zip(retrieved_chunks, retrieved_metas, distances))

        # Sort by distance (ascending = better)
        combined.sort(key=lambda x: x[2])    

        # Pair chunks with their metadata 
        context_pairs = [
            (doc, {**meta, "distance": dist})
            for doc, meta, dist in combined
        ]

        if not context_pairs:
            print("❌ No relevant information found in the resume.")
            continue

        # 2.GENERATE: Send the question + chunks to Gemini
        print("🧠 Thinking...")
        try:
            answer = generate_answer(user_query, context_pairs)
            print(f"\n💡 AI ANSWER:\n{answer}")
        except Exception as e:
            print(f"⚠️ Generation Error: {e}")

if __name__ == "__main__":
    main()                