# 📚 From-Scratch-RAG-System

## 🚀 Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system built from scratch for question answering over PDF documents.

It processes raw PDFs, converts them into semantically meaningful chunks, stores them in a vector database, and retrieves relevant context at query time to generate accurate answers using an LLM.

---

## 🧠 Key Features

* ✅ PDF ingestion using PyMuPDF
* ✅ Semantic chunking (sentence-aware + similarity-based)
* ✅ Embedding generation using SentenceTransformers
* ✅ Vector storage with ChromaDB
* ✅ Top-K semantic retrieval
* ✅ LLM-based answer generation
* ✅ Evaluation pipeline with multiple query types
* ✅ Duplicate document detection
* ✅ Batch processing for large PDFs

---

## ⚙️ Tech Stack

* **Language**: Python
* **Embedding Model**: all-MiniLM-L6-v2
* **Vector DB**: ChromaDB
* **PDF Processing**: PyMuPDF (fitz)
* **LLM**: Google Generative AI API
* **Environment Management**: python-dotenv

---

## 📂 Project Structure

```
From-Scratch-RAG-System/
│
├── data/
│   ├── raw_pdfs/        # PDFs to be processed
│   └── processed/       # Already ingested PDFs
│
├── src/
│   ├── ingestor.py      # PDF → chunks → vector DB
│   ├── chunker.py       # Semantic chunking logic
│   ├── database.py      # ChromaDB storage (with batching)
│   ├── retriever.py     # Query → relevant chunks
│   ├── generator.py     # LLM answer generation
│   ├── evaluation.py    # Evaluation pipeline
│   ├── config.py        # Environment setup
│   └── __init__.py
│
├── vector_db/           # Persistent vector database
├── evaluation.txt       # Evaluation outputs
├── requirements.txt
└── README.md
```

---

## 🔄 Workflow

### Ingestion Pipeline

1. Load PDF files from `data/raw_pdfs/`
2. Extract text using PyMuPDF
3. Clean and normalize text
4. Split into semantic chunks
5. Generate embeddings
6. Store in ChromaDB with metadata

---

### Retrieval + Generation Pipeline

1. User enters a query
2. Query is converted into an embedding
3. Top-K relevant chunks are retrieved
4. Context is passed to the LLM
5. Final answer is generated

---

## 🧪 Evaluation

The system is tested using multiple query types:

* Fact-based questions
* Deep reasoning questions
* Numeric queries
* Negative queries (not present in data)

Evaluation output is saved to:

```
evaluation_results.txt
```

---

## 📊 Design Decisions

### 🔹 Semantic Chunking

Uses sentence-aware semantic chunking instead of fixed-size splitting, improving retrieval relevance.

### 🔹 Smaller Chunks + Higher Recall

Chunks are smaller (~20 words on average), and more chunks are retrieved (e.g., 40) to reduce the risk of missing important context.

### 🔹 Batch Insertion

Large documents are handled using batched inserts into ChromaDB to avoid size limitations.

### 🔹 Duplicate Detection

Prevents re-ingestion of already processed PDFs using metadata filtering.

---

## ⚠️ Limitations

* Retrieval quality depends on embedding model (MiniLM is lightweight, not state-of-the-art)
* Tables and structured layouts are not fully preserved
* Context fragmentation can occur due to aggressive chunking
* No reranking or hybrid retrieval yet

---

## 🔮 Future Improvements

* Add reranking (cross-encoder / LLM-based)
* Improve chunking with advanced libraries (LlamaIndex / LangChain)
* Implement hybrid search (BM25 + embeddings)
* Add structured data handling (tables)
* Build API or UI interface
* Extend into Agentic RAG system

---

## 📂 Data Setup

This repository does not include PDF files.

To use the system:
1. Add your PDF files to:
   data/raw_pdfs/
2. Run the ingestor:
   python src/ingestor.py

Processed files will be moved automatically to:
   data/processed/

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone <your-repo-link>
cd From-Scratch-RAG-System
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Setup environment variables

Create a `.env` file:

```
GOOGLE_API_KEY=your_key_here
HF_TOKEN=your_token_here
```

### 4. Add PDFs

Place PDFs inside:

```
data/raw_pdfs/
```

### 5. Run ingestion

```
python src/ingestor.py
```

### 6. Run evaluation

```
python src/evaluation.py
```

---

## 💡 What I Learned

* End-to-end RAG pipeline design
* Trade-offs between chunk size and retrieval count
* Importance of semantic chunking
* Handling large-scale ingestion with batching
* Debugging real-world pipeline issues
* Limitations of naive retrieval systems

---

## 📌 Conclusion

This project demonstrates a complete RAG pipeline built from scratch, focusing on practical engineering trade-offs and system design rather than relying on high-level frameworks.

It provides a solid foundation for building more advanced systems such as hybrid retrieval or agentic RAG pipelines.

---

## 📬 Contact

Open to discussions, feedback, and collaboration.
