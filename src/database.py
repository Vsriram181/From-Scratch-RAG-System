import chromadb
from chromadb.utils import embedding_functions
import os
import uuid

# Define where the database will live on your hard drive
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, "vector_db")

def save_to_vector_db(chunks, filename, batch_size=4000):
    """ Takes text chunks, turns them into vectors, and saves them to disk (with batching). """

    # ✅ 1. Safety check (empty chunks)
    if not chunks:
        print(f"⚠️ No chunks to store for '{filename}'")
        return

    # 1. Initialize the Chroma Client
    client = chromadb.PersistentClient(path=DB_PATH)

    # 2. Embedding Model
    model_name = "all-MiniLM-L6-v2"
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=model_name
    )

    # 3. Collection
    collection = client.get_or_create_collection(
        name="my_resume_project",
        embedding_function=embedding_func
    )

    # ✅ 2. Optimized duplicate check (limit=1)
    existing_check = collection.get(where={"source": filename}, limit=1)
    if len(existing_check['ids']) > 0:
        print(f"⚠️ Skipping ingestion: '{filename}' is already in the database.")
        return

    # 5. Prepare data
    ids = [str(uuid.uuid4()) for _ in range(len(chunks))]
    metadatas = [{"source": filename} for _ in range(len(chunks))]

    print(f"📦 Saving {len(chunks)} chunks in batches of {batch_size}...")

    # ✅ 3. Batch insert with improved logging
    for i in range(0, len(chunks), batch_size):
        batch_chunks = chunks[i:i + batch_size]
        batch_ids = ids[i:i + batch_size]
        batch_meta = metadatas[i:i + batch_size]

        collection.add(
            documents=batch_chunks,
            ids=batch_ids,
            metadatas=batch_meta
        )

        print(f"   ✅ Batch {i//batch_size + 1}: {len(batch_chunks)} chunks")

    print(f"🎉 Successfully saved {len(chunks)} chunks to {DB_PATH}")


if __name__ == "__main__":
    # Test run
    save_to_vector_db(
        ["This is a test chunk.", "This is another test chunk."],
        filename="test_file.pdf"
    )