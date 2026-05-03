import chromadb
import os

# Use the same path logic as your database.py
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, "vector_db")

def inspect():
    if not os.path.exists(DB_PATH):
        print(f"❌ Database folder not found at: {DB_PATH}")
        return

    client = chromadb.PersistentClient(path=DB_PATH)
    
    try:
        collection = client.get_collection(name="my_resume_project")
        
        count = collection.count()
        print(f"--- 📊 DATABASE SUMMARY ---")
        print(f"Total Chunks: {count}")

        if count > 0:
            # Get metadata to see which files are inside
            data = collection.get(include=['metadatas'])
            sources = set([m['source'] for m in data['metadatas'] if m and 'source' in m])
            print(f"Unique Files: {list(sources)}")
        else:
            print("Database is empty.")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    inspect()