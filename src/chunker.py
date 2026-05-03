from sentence_transformers import SentenceTransformer
import numpy as np
import re

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def split_into_sentences(text):
    """Simple sentence splitter"""
    sentences = re.split(r'(?<=[.!?]) +', text)
    return [s.strip() for s in sentences if s.strip()]


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def create_semantic_chunks(text, similarity_threshold=0.75, max_chunk_size=5):
    """
    Groups sentences into chunks based on semantic similarity.
    
    similarity_threshold:
        Lower → more splits
        Higher → bigger chunks
    """

    sentences = split_into_sentences(text)

    if not sentences:
        return []

    # Step 1: Embed all sentences
    embeddings = model.encode(sentences)

    chunks = []
    current_chunk = [sentences[0]]

    for i in range(1, len(sentences)):
        sim = cosine_similarity(embeddings[i], embeddings[i - 1])

        # If similar → same chunk
        if sim >= similarity_threshold and len(current_chunk) < max_chunk_size:
            current_chunk.append(sentences[i])
        else:
            # Start new chunk
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentences[i]]

    # Add last chunk
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


if __name__ == "__main__":
    test_text = """Climate change affects agriculture. 
    Crop yields may decline due to temperature rise. 
    Water scarcity increases. 
    Machine learning is used in many industries. 
    AI systems require data."""

    chunks = create_semantic_chunks(test_text)

    for i, c in enumerate(chunks):
        print(f"\nChunk {i+1}: {c}")