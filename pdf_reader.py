"""Extract text from PDF files using pdfplumber."""

from pathlib import Path
from typing import BinaryIO, Union

import pdfplumber

PdfSource = Union[str, Path, BinaryIO]


def extract_text_from_pdf(pdf_source: PdfSource) -> str:
    """
    Read a PDF and return all extractable text.

    Args:
        pdf_source: File path or a file-like object (e.g. Streamlit upload).

    Returns:
        Combined text from every page as a single string.

    Raises:
        ValueError: If the file is missing, not a PDF, invalid, or has no text.
    """
    if isinstance(pdf_source, (str, Path)):
        path = Path(pdf_source)

        if not path.exists():
            raise ValueError(f"File not found: {pdf_source}")

        if path.suffix.lower() != ".pdf":
            raise ValueError(f"Not a PDF file: {pdf_source}")

    text_parts = []

    try:
        with pdfplumber.open(pdf_source) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text.strip())
    except Exception as error:
        raise ValueError(f"Could not read PDF file: {error}") from error

    if not text_parts:
        raise ValueError("The PDF has no extractable text.")

    return "\n\n".join(text_parts)
