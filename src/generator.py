from google import genai
import os
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Initialize the new Client
client = genai.Client(api_key=api_key)

def generate_answer(question, context_pairs):
    """ 
    Sends the question and retrieved chunks to Gemini to get human answer.
    Using the 2026 'google-genai'SDK to get the respinses.
    """

    # Combine the list of chunks into one big string
    # Build context with source labels
    context_text = "\n\n".join(
        [f"[Source: {m.get('source','unknown')} | score: {m.get('distance', 0):.3f}]\n{d}"
         for d, m in context_pairs]
    )

    # The "System Prompt" - This s the secret sauce
    prompt = f"""
    You are a question-answering assistant.

    Instructions:
    - Use ONLY the provided context.
    - Identify the chunks that are most relevant to the question based on their content.
    - Distance scores indicate relevance (lower is better), but do not rely on them blindly—prioritize clear and direct evidence.
    - Use the most relevant and informative chunks first.
    - You may combine information across sources if they are consistent and support the answer.
    - If sources conflict, prefer the information that is more clearly supported by the context.
    - Do not make assumptions beyond the given context.
    - If the answer is not clearly supported, say "Not found in documents."
    - Cite the source(s) you used in your answer.

     
    Context:
    {context_text}
    
    Question: {question}
    Answer:
    """
    
    # In the new SDK, we use models.generate_content
    response = client.models.generate_content(
        model='models/gemini-2.5-flash', # Using updated 2.5 Flash model
        contents=prompt
    )
    return response.text

if __name__ == "__main__":
    # Small test
    fake_context = ["Sriram studied at MEC.", "He got a CGPA of 7.94."]
    try:
        print("--- TESTING GENERATOR ---")
        answer = generate_answer("What was his CGPA?", fake_context)
        print(f"AI ANSWER: {answer}")
    except Exception as e:
        print(f"Error: {e}")