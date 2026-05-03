from config import setup_env
setup_env()
import fitz  # PyMuPDF
import os
import re
from chunker import create_semantic_chunks
from database import save_to_vector_db

# GLOBAL PATH SETUP
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

RAW_FOLDER = os.path.join(PROJECT_ROOT, "data", "raw_pdfs")
PROCESSED_FOLDER = os.path.join(PROJECT_ROOT, "data", "processed")

os.makedirs(PROCESSED_FOLDER, exist_ok=True)


def clean_text(raw_text):
    """Light cleaning without destroying structure"""

    # Normalize spaces but KEEP paragraph structure
    cleaned = re.sub(r'[ \t]+', ' ', raw_text)

    # Normalize multiple newlines
    cleaned = re.sub(r'\n+', '\n', cleaned)

    return cleaned.strip()


def extract_text_from_pdf(pdf_path):
    """Extract text from PDF"""

    if not os.path.exists(pdf_path):
        print(f"❌ Error: File {pdf_path} does not exist.")
        return ""

    text = ""

    with fitz.open(pdf_path) as doc:
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += page.get_text()

    return text


def process_all_pdfs():
    """Main ingestion pipeline"""

    files = [f for f in os.listdir(RAW_FOLDER) if f.endswith(".pdf")]

    if not files:
        print("⚠️ No PDFs found in raw_pdfs folder.")
        return

    for file in files:
        pdf_path = os.path.join(RAW_FOLDER, file)

        print("\n" + "=" * 50)
        print(f"📄 Processing: {file}")

        # 1. Extract
        content = extract_text_from_pdf(pdf_path)

        if not content:
            print("⚠️ Skipping empty or unreadable file.")
            continue

        # 2. Clean
        final_text = clean_text(content)

        # 3. Chunk
        chunks = create_semantic_chunks(
            final_text,
            similarity_threshold=0.75,
            max_chunk_size=10
        )

        if not chunks:
            print("⚠️ No chunks created. Skipping.")
            continue

        # 4. Stats (very useful for tuning)
        print(f"📊 Total chunks: {len(chunks)}")

        avg_len = sum(len(c.split()) for c in chunks) / len(chunks)
        print(f"📏 Avg chunk length: {avg_len:.2f} words")

        # 5. Save
        print("💾 Saving to vector DB...")
        save_to_vector_db(chunks, file)

        # 6. Move to processed
        try:
            os.rename(
                pdf_path,
                os.path.join(PROCESSED_FOLDER, file)
            )
            print(f"📁 Moved to processed/: {file}")
        except Exception as e:
            print(f"⚠️ Could not move file: {e}")

    print("\n✅ Ingestion complete.")


if __name__ == "__main__":
    process_all_pdfs()