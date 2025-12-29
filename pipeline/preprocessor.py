import streamlit as st
from loaders.pdf_loader import load_pdf
from loaders.text_loader import load_text
from chunking.text_chunker import chunk_text


@st.cache_data(show_spinner="📄 Processing documents...")
def preprocess_documents(files):
    """
    Loads, reads, and chunks all uploaded documents.
    This runs ONLY ONCE per upload (cached).
    """
    all_chunks = []

    for file in files:
        if file.name.endswith(".pdf"):
            text = load_pdf(file)
        elif file.name.endswith(".txt"):
            text = load_text(file)
        else:
            continue

        chunks = chunk_text(text)
        all_chunks.extend(chunks)

    return all_chunks