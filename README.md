# AI Report Summarization Agent

Upload a PDF report and generate an executive summary, key findings, and recommendations using Google's Gemini API.

## Tech Stack

- Python 3.14
- Streamlit
- Gemini API (`google-generativeai`)
- pdfplumber
- python-dotenv

## Setup

1. Clone or download this project.

2. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and add your Gemini API key:

```bash
copy .env.example .env
```

Edit `.env`:

```
GEMINI_API_KEY=your_actual_api_key_here
```

Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).

## Run

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`).

## Usage

1. Upload a PDF report.
2. Click **Generate Summary**.
3. View the executive summary, key findings, and recommendations.
4. Download the result as Markdown or plain text.

## Project Structure

```
report-summarizer/
├── app.py              # Streamlit UI
├── pdf_reader.py       # PDF text extraction
├── summarizer.py       # Gemini API integration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore
└── README.md
```
