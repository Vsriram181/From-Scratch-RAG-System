import chromadb
from chromadb.utils import embedding_functions
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, "vector_db")

def retrieve_chunks(question):
    # 1. Connect to the same folder
    client = chromadb.PersistentClient(path=DB_PATH)
    
    # 2. Use the SAME translator (model) we used to save
    model_name = "all-MiniLM-L6-v2"
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=model_name)
    
    # 3. Get the collection
    collection = client.get_collection(name="my_resume_project", embedding_function=embedding_func)
    
    # 4. Search!
    results = collection.query(
        query_texts=[question],
        n_results=40  # Give me the top 4 best matches
    )
    
    return results

if __name__ == "__main__":
    # Test Question
    my_question = "Where did Sriram study for his Bachelor of Engineering?"
    
    print(f"Searching for: {my_question}...")
    answer_chunks = retrieve_chunks(my_question)
    
    print("\n--- Top Matches Found in Vector DB ---")
    for doc in answer_chunks['documents'][0]:
        print(f"Match: {doc}\n")