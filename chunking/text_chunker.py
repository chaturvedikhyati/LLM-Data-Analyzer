def chunk_text(text, chunk_size=500, overlap=100):
    """
    Splits text into overlapping chunks.

    Args:
        text (str): Full document text
        chunk_size (int): Number of characters per chunk
        overlap (int): Overlap between chunks

    Returns:
        list[str]: List of text chunks
    """

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        # Move start forward but keep overlap
        start = end - overlap

    return chunks