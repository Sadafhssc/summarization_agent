"""Send report text to Gemini API and return a formatted summary."""

import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"

PROMPT = """You are a professional report analysis assistant.

Analyze the report and provide:

# Executive Summary

# Key Findings

# Recommendations

Keep the output concise, professional, and easy to understand.

Only use information from the report. Do not invent facts.

---
REPORT:
{report_text}
"""


def _get_model() -> genai.GenerativeModel:
    """Configure Gemini using the API key from .env."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key.strip() == "" or api_key == "your_api_key_here":
        raise ValueError(
            "GEMINI_API_KEY is missing. Add your key to the .env file."
        )

    genai.configure(api_key=api_key)
    return genai.GenerativeModel(MODEL_NAME)


def generate_report_summary(report_text: str) -> str:
    """
    Send extracted report text to Gemini and return a formatted summary.

    Args:
        report_text: Plain text extracted from the PDF.

    Returns:
        Formatted summary with Executive Summary, Key Findings, and Recommendations.

    Raises:
        ValueError: If input is empty or the Gemini API call fails.
    """
    if not report_text or not report_text.strip():
        raise ValueError("Report text is empty. Cannot generate a summary.")

    model = _get_model()
    prompt = PROMPT.format(report_text=report_text)

    try:
        response = model.generate_content(prompt)
    except Exception as error:
        raise ValueError(f"Gemini API error: {error}") from error

    if not response.text:
        raise ValueError("Gemini returned an empty response. Please try again.")

    return response.text.strip()
