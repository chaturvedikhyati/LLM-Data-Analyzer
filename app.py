import streamlit as st

from pipeline.analyzer import analyze_documents
from pipeline.preprocessor import preprocess_documents


# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="LLM Data Analyzer",
    layout="wide"
)

st.title("📄 LLM Data Analyzer")


# -----------------------------
# Session State Initialization
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "document_chunks" not in st.session_state:
    st.session_state.document_chunks = []

if "files_processed" not in st.session_state:
    st.session_state.files_processed = False


# -----------------------------
# Clear Chat Button (FIXED)
# -----------------------------
if st.button(
    "🗑️ Clear Chat",
    disabled=len(st.session_state.chat_history) == 0
):
    st.session_state.chat_history = []
    st.rerun()


# -----------------------------
# File Upload (MULTI FILE)
# -----------------------------
uploaded_files = st.file_uploader(
    "Upload PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


# -----------------------------
# Preprocess Files (ONCE)
# -----------------------------
if uploaded_files and not st.session_state.files_processed:
    with st.spinner("Processing documents..."):
        st.session_state.document_chunks = preprocess_documents(uploaded_files)
        st.session_state.files_processed = True

        st.success("Documents processed successfully!")


# -----------------------------
# Question Input
# -----------------------------
question = st.text_input("Ask a question about the documents")


# -----------------------------
# Ask Button
# -----------------------------
if st.button("Ask"):
    if not uploaded_files:
        st.warning("Please upload at least one document.")
    elif not question:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Analyzing documents..."):
            answer = analyze_documents(
                st.session_state.document_chunks,
                question
            )

            st.session_state.chat_history.append({
                "question": question,
                "answer": answer
            })

            # 🔥 IMPORTANT: force UI update
            st.rerun()


# -----------------------------
# Chat History Display
# -----------------------------
st.subheader("💬 Chat History")

for chat in reversed(st.session_state.chat_history):
    st.markdown("**👤 You:**")
    st.write(chat["question"])

    st.markdown("**🤖 Assistant:**")
    st.write(chat["answer"])

    st.markdown("---")
