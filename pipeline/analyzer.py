from retriever.similarity_search import get_top_k_chunks
from llm.prompt_builder import build_prompt
from llm.llm_client import call_llm


def analyze_documents(chunks, question: str) -> str:
    """
    Analyzes preprocessed document chunks and answers the question.
    """
    # Step 1: Retrieve relevant chunks
    top_chunks = get_top_k_chunks(question, chunks, k=5)

    # Step 2: Build prompt
    prompt = build_prompt(top_chunks, question)

    # Step 3: Call LLM
    answer = call_llm(prompt)

    return answer
