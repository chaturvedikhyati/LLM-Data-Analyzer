import numpy as np
from embeddings.embedder import embed_text


def cosine_similarity(vec1, vec2):
    return np.dot(vec1, vec2) / (
        np.linalg.norm(vec1) * np.linalg.norm(vec2)
    )


def get_top_k_chunks(query, chunks, k=3):
    query_embedding = embed_text(query)

    scores = []

    for chunk in chunks:
        chunk_embedding = embed_text(chunk)
        similarity = cosine_similarity(query_embedding, chunk_embedding)
        scores.append((chunk, float(similarity)))  # 🔥 force scalar

    # Sort by similarity score
    scores.sort(key=lambda x: x[1], reverse=True)

    top_chunks = [chunk for chunk, _ in scores[:k]]
    return top_chunks
