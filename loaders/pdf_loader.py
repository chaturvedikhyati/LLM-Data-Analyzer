from PyPDF2 import PdfReader

def load_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file.

    Args:
        file_path (str): Path to the PDF file

    Returns:
        str: Extracted clean text
    """
    reader = PdfReader(file_path)
    text = []

    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text()

        if page_text:
            # Basic cleanup
            cleaned = page_text.replace("\n", " ").strip()
            text.append(cleaned)

    return " ".join(text)