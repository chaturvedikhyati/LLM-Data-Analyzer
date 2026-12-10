# 📄 LLM Data Analyzer (Modular RAG Pipeline)

An interactive **Retrieval-Augmented Generation (RAG)** web application built with **Streamlit** that ingests multiple PDF and plain-text documents, chunks and embeds their content using `all-MiniLM-L6-v2`, retrieves the most relevant context via cosine similarity, and answers user queries through an OpenAI-compatible LLM API.

---

## ✨ Features

- **Multi-File Document Ingestion**: Upload and parse multiple `.pdf` and `.txt` files (`PyPDF2` + text loader).
- **Custom Text Chunking & Preprocessing**: Splits extracted text into searchable chunks stored in session state.
- **Semantic Retrieval**: Computes dense vector embeddings with `sentence-transformers` (`all-MiniLM-L6-v2`) and ranks top-k chunks using NumPy cosine similarity.
- **Grounded Q&A Chat UI**: Interactive Streamlit chat interface with conversation history and one-click chat reset.
- **Modular Architecture**: Clean separation across `loaders/`, `chunking/`, `embeddings/`, `retriever/`, `llm/`, `pipeline/`, and `utils/`.

---

## 🏗️ Project Structure

```text
LLM-Data-Analyzer/
├── app.py                     # Streamlit UI & session state management
├── loaders/
│   ├── pdf_loader.py          # PDF text extraction via PyPDF2
│   └── text_loader.py         # Plain text loader
├── chunking/
│   └── text_chunker.py        # Document chunking logic
├── embeddings/
│   └── embedder.py            # Cached SentenceTransformer ("all-MiniLM-L6-v2")
├── retriever/
│   └── similarity_search.py   # NumPy cosine similarity & top-k ranking
├── llm/
│   ├── prompt_builder.py      # Context-grounded prompt construction
│   └── llm_client.py          # OpenAI-compatible chat completion client (gpt-4o-mini)
├── pipeline/
│   ├── preprocessor.py        # End-to-end document preprocessing
│   └── analyzer.py            # Retrieve -> build prompt -> LLM inference
└── utils/
    ├── config.py              # Environment variable configuration
    └── logger.py              # Application logging
```

---

## ⚙️ Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/chaturvedikhyati/LLM-Data-Analyzer.git
   cd LLM-Data-Analyzer
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your credentials:
   ```env
   AIPIPE_TOKEN=your_api_token_here
   AIPIPE_OPENAI_BASE=https://aipipe.org/openai/v1
   ```

5. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```
