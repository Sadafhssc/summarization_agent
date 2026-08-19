# Document Summarizer Agent

Document Summarizer Agent is an AI-powered Python application that automatically generates concise and meaningful summaries from uploaded documents.

The application uses the Google Gemini API to analyze document content and extract the most important information, helping users understand lengthy documents more efficiently.

It is designed for use cases such as summarizing research papers, lecture notes, reports, and other text-heavy documents.

## Features

* AI-powered document summarization
* Support for PDF, DOCX, and TXT files
* Automatic text extraction from documents
* Text preprocessing before summarization
* Google Gemini API integration
* Concise and meaningful AI-generated summaries
* Document upload functionality
* Simple application interface
* Environment-based API key configuration

## Tech Stack

* Python
* Google Gemini API
* Flask
* PyPDF2
* python-docx
* python-dotenv

## Project Structure

```text
summarization_agent/
├── app.py
├── pdf_reader.py
├── summarizer.py
├── test.py
├── requirements.txt
├── .env.example
├── .gitignore
├── Research_Paper_AI_Report_Summarization_Agent.md
└── README.md
```

## How It Works

The application follows a document-processing and AI summarization pipeline:

```text
Document Upload
      |
      v
File Type Detection
      |
      v
Text Extraction
      |
      v
Text Preprocessing
      |
      v
Google Gemini API
      |
      v
Summary Generation
      |
      v
Summary Display
```

The application first extracts readable text from the uploaded document. The processed content is then sent to the Gemini API, which analyzes the document and generates a concise summary containing the most relevant information.

## Supported File Formats

* PDF
* DOCX
* TXT

## Getting Started

### Prerequisites

Make sure you have the following installed:

* Python 3.x
* pip
* Google Gemini API key

### Clone the Repository

```bash
git clone https://github.com/Sadafhssc/summarization_agent.git
```

Navigate to the project directory:

```bash
cd summarization_agent
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your Gemini API key.

### Run the Application

```bash
python app.py
```

## Usage

1. Start the application.
2. Upload a supported document.
3. The application extracts and processes the document text.
4. The processed content is sent to the Gemini API.
5. Gemini generates a concise summary.
6. The generated summary is presented to the user.

## Core Concepts

This project demonstrates practical experience with:

* Generative AI integration
* Google Gemini API
* Prompt-based text summarization
* Document processing
* PDF text extraction
* DOCX text extraction
* File handling
* Environment variables
* Python application architecture
* API communication
* Automated testing

## Use Cases

The application can be useful for:

* Summarizing research papers
* Reviewing lengthy reports
* Condensing lecture notes
* Extracting important information from documents
* Quickly understanding large amounts of text
* Assisting with document-based research

## Future Improvements

* Multi-language summarization
* Multiple summary lengths
* Different summarization modes
* Chat with uploaded documents
* Key-point and keyword extraction
* Question answering from documents
* Improved document preprocessing
* React-based frontend
* User authentication
* Summary history
* Downloadable summaries
* Support for additional document formats

## Author

**Sadaf Javed**

Software Engineering Student and Web Developer

## Connect With Me

[LinkedIn — Sadaf Javed](https://www.linkedin.com/in/Sadaf-Javed/)
