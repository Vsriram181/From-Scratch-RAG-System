from src.config import setup_env
setup_env()

from src.retriever import retrieve_chunks
from src.generator import generate_answer

# Test cases
test_cases = [
    {"question": "What temperature increase is discussed in the report?", "type": "fact"},
    {"question": "What are the impacts of climate change on agriculture?", "type": "deep"},
    {"question": "Who authored or signed the report?", "type": "fact"},
    {"question": "Which country ranks highest in the development report?", "type": "numeric"},
    {"question": "What inequality issues are discussed?", "type": "deep"},
    {"question": "What is the GDP of India mentioned in the report?", "type": "negative"},
]

# 📝 Store all logs
output_lines = []

def log(text):
    print(text)
    output_lines.append(text)


def run_evaluation():
    for i, test in enumerate(test_cases):
        question = test["question"]

        log("\n" + "=" * 60)
        log(f"Test {i+1}: {test['type']}")
        log(f"Question: {question}")

        # 🔍 Step 1: Retrieve
        results = retrieve_chunks(question)

        retrieved_chunks = results.get('documents', [[]])[0]
        retrieved_metas = results.get('metadatas', [[]])[0]
        distances = results.get('distances', [[]])[0]

        # Sanity check
        if not (len(retrieved_chunks) == len(retrieved_metas) == len(distances)):
            log("⚠️ mismatch in retrieval outputs")

        # Handle empty retrieval
        if not retrieved_chunks:
            log("\n--- Retrieved Chunks ---")
            log("None")
            log("\n--- Answer ---")
            log("Not found in documents")
            continue

        # Combine + sort by similarity
        combined = list(zip(retrieved_chunks, retrieved_metas, distances))
        combined.sort(key=lambda x: x[2])  # lower distance = better

        context_pairs = [
            (doc, {**meta, "distance": dist})
            for doc, meta, dist in combined
        ]

        log(f"\nTotal chunks retrieved: {len(context_pairs)}")

        # 🧠 Show top chunks (full text, since chunks are small)
        log("\n--- Top Retrieved Chunks ---")
        for j, (doc, meta) in enumerate(context_pairs[:15]):  # limit for readability
            clean_doc = doc.replace("\n", " ")
            log(f"\nChunk {j+1} (source={meta.get('source')} | dist={meta.get('distance'):.4f}):")
            log(clean_doc)

        # 🤖 Step 2: Generate answer
        log("\n--- Answer ---")
        try:
            answer = generate_answer(question, context_pairs)
            log(answer)
        except Exception as e:
            log(f"⚠️ Generation Error: {e}")
            log("Skipping this question...")


if __name__ == "__main__":
    run_evaluation()

    # 💾 Save results to file
    with open("evaluation_results.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))

    print("\n📁 Results saved to evaluation_results.txt")