def load_text(file_path: str) -> str:
    """
    Reads text from a .txt file safely.

    Args:
        file_path (str): Path to text file

    Returns:
        str: File content as string
    """
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        text = file.read()

    # Basic cleanup
    return text.replace("\n", " ").strip()