from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

print("--- 🔍 FETCHING AVAILABLE MODELS ---")

try:
    # client.models.list() returns an iterable of Model objects
    for model in client.models.list():
        # Use 'supported_actions' to see capabilities like 'generateContent'
        actions = ", ".join(model.supported_actions)
        print(f"Model: {model.name:40} | Actions: {actions}")
        
except Exception as e:
    print(f"❌ Failed to list models: {e}")