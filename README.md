# Developer Knowledge RAG

A lightweight, local **Retrieval-Augmented Generation (RAG)** system designed to answer technical questions by searching developer documentation (AWS, Django, Docker, Python) and generating contextual answers using open-source machine learning models.

---

## 📌 What is This Project?

**Developer Knowledge RAG** is an offline-capable Question Answering (QA) assistant. Instead of relying solely on an LLM's pre-trained memory (which can hallucinate or omit specific internal facts), this application uses **Retrieval-Augmented Generation (RAG)**:

1. **Retrieves** the most relevant documentation snippets from a local knowledge base (`data/documents/`).
2. **Augments** a prompt with those retrieved snippets as context.
3. **Generates** a concise, accurate answer using a local Hugging Face LLM strictly based on the provided context.

---

## ⚙️ How It Works (Architecture & Pipeline)

```
  ┌──────────────────────┐
  │  Markdown Documents  │ (data/documents/*.md)
  └──────────┬───────────┘
             │
             ▼ 1. Load Documents (src/document_loder.py)
  ┌──────────────────────┐
  │     Loaded Text      │
  └──────────┬───────────┘
             │
             ▼ 2. Sliding Window Chunking (src/chunker.py)
  ┌──────────────────────┐
  │     Text Chunks      │ (chunk_size=80 words, overlap=20 words)
  └──────────┬───────────┘
             │
             ▼ 3. Vector Embeddings (src/embeddings.py)
  ┌──────────────────────┐
  │  SentenceTransformer │ (all-MiniLM-L6-v2)
  └──────────┬───────────┘
             │
             ▼ 4. Vector Store Indexing (src/vector_store.py)
  ┌──────────────────────┐
  │     FAISS Index      │ (IndexFlatIP for cosine similarity)
  └──────────┬───────────┘
             │
   ==========┼==========================================
             │ User Query Input (main.py)
             ▼ 5. Query Vector Search (src/retriever.py)
  ┌──────────────────────┐
  │ Top-3 Context Chunks │
  └──────────┬───────────┘
             │
             ▼ 6. Prompt Construction & Generation (src/rag.py & src/llm.py)
  ┌──────────────────────┐
  │  Qwen2.5-0.5B LLM    │ (Hugging Face Transformers Pipeline)
  └──────────┬───────────┘
             │
             ▼
  ┌──────────────────────┐
  │ Answer + Citations   │
  └──────────────────────┘
```

### Key Components

1. **Document Loader (`src/document_loder.py`)**:
   Loads markdown (`.md`) knowledge documents from the `data/documents/` folder into structured memory objects containing text and document source metadata.

2. **Chunker (`src/chunker.py`)**:
   Splits large documents into manageable text chunks using a sliding window algorithm (80 words per chunk with a 20-word overlap). Overlap ensures context isn't broken across boundaries.

3. **Embeddings Engine (`src/embeddings.py`)**:
   Uses `sentence-transformers` with the model `all-MiniLM-L6-v2` to convert text chunks into normalized 384-dimensional dense vector embeddings.

4. **Vector Store (`src/vector_store.py`)**:
   Uses Meta's `FAISS` (`faiss-cpu`) with an Inner Product index (`IndexFlatIP`) to perform fast similarity searches over vector embeddings.

5. **Retriever (`src/retriever.py`)**:
   Encodes the user's question into a vector embedding and queries the FAISS vector store to retrieve the top $K$ ($k=3$) most relevant chunks.

6. **Local LLM (`src/llm.py`)**:
   Loads `Qwen/Qwen2.5-0.5B-Instruct` via Hugging Face `transformers` pipeline to run text generation completely locally without requiring API keys.

7. **RAG Orchestrator (`src/rag.py`)**:
   Glues the Retriever and Local LLM together. It constructs a system prompt instructing the LLM to answer using *only* the retrieved context and to state `"I don't have enough information in the documents."` if the answer is missing.

---

## 📁 Directory Structure

```
developer-knowledge-rag/
├── data/
│   └── documents/          # Knowledge base markdown documents
│       ├── aws.md          # AWS documentation & concepts
│       ├── django.md       # Django framework reference
│       ├── docker.md       # Docker containerization notes
│       └── python.md       # Python programming basics
├── src/
│   ├── __init__.py
│   ├── chunker.py          # Text chunking logic
│   ├── document_loder.py   # Document loading from filesystem
│   ├── embeddings.py       # SentenceTransformer vector embeddings
│   ├── llm.py              # Local Qwen2.5 LLM inference engine
│   ├── rag.py              # RAG pipeline orchestration
│   ├── retriever.py        # Semantic search over FAISS
│   └── vector_store.py     # FAISS index wrapper
├── tests/
│   ├── __init__.py
│   └── test_retrieval.py   # Test script for vector retrieval evaluation
├── main.py                 # Interactive CLI entry point
├── requirements.txt        # Python package dependencies
└── README.md               # Project documentation
```

---

## 🛠️ Requirements & Installation

### Prerequisites
- **Python 3.8+**
- Recommended: Dedicated GPU for faster LLM inference (CPU execution is fully supported).

### Setup Instructions

1. **Clone or open the repository**:
   ```bash
   cd developer-knowledge-rag
   ```

2. **Create and activate a virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 How to Run & Use

### 1. Run the Interactive CLI Assistant

Execute `main.py` to start the interactive query loop:

```bash
python main.py
```

#### Example Session:
```text
Building knowledge base...
Loading embedding model...
Loading language model...

Created 4 chunks

Ask a question (type 'exit' to quit): What is Django middleware?

Answer:
Django middleware is a framework of hooks into Django's request/response processing. It's a light, low-level "plugin" system for globally altering Django's input or output.

Sources:
- django.md (score=0.824)
- python.md (score=0.412)
- docker.md (score=0.105)
```

### 2. Test Document Retrieval

To test vector retrieval independently without launching the LLM:

```bash
python -m tests.test_retrieval
```

---

## 🔧 Customization & Expansion

- **Add Custom Documents**: Simply drop any new `.md` files into the `data/documents/` directory. They will be loaded automatically on the next run.
- **Adjust Chunking Parameters**: Edit `chunk_size` or `overlap` in [`src/chunker.py`](file:///c:/ai-practical/developer-knowledge-rag/src/chunker.py).
- **Change Models**:
  - Embedding Model: Change `MODEL_NAME` in [`src/embeddings.py`](file:///c:/ai-practical/developer-knowledge-rag/src/embeddings.py) (e.g. `all-mpnet-base-v2`).
  - Language Model: Change `model` in [`src/llm.py`](file:///c:/ai-practical/developer-knowledge-rag/src/llm.py) (e.g. `Qwen/Qwen2.5-1.5B-Instruct` or `meta-llama/Llama-3.2-1B-Instruct`).

---

## 🧰 Tech Stack

| Component | Library / Model | Description |
| :--- | :--- | :--- |
| **Embeddings** | [`sentence-transformers`](https://sbert.net/) (`all-MiniLM-L6-v2`) | Converts text chunks to dense vectors |
| **Vector Database** | [`faiss-cpu`](https://github.com/facebookresearch/faiss) | Fast vector similarity search index |
| **Language Model** | [`transformers`](https://huggingface.co/docs/transformers) (`Qwen/Qwen2.5-0.5B-Instruct`) | Local text generation |
| **Deep Learning** | [`torch`](https://pytorch.org/) | Deep learning framework runtime |
