# AI-Powered Report Summarization Agent Using Large Language Models: Design, Implementation, and Evaluation

---

**A Research Paper on Automated PDF Report Analysis and Summarization**

| | |
|---|---|
| **Project Title** | AI Report Summarization Agent |
| **Domain** | Natural Language Processing, Document Intelligence, Human–Computer Interaction |
| **Technologies** | Python 3.14, Streamlit, Google Gemini API, pdfplumber |
| **Date** | June 2026 |

---

## Abstract

Organizations generate vast quantities of lengthy PDF reports spanning finance, healthcare, research, legal compliance, and operations. Manual review of these documents is time-consuming, expensive, and prone to inconsistency. This paper presents the design, implementation, and preliminary evaluation of an **AI Report Summarization Agent**—a lightweight, production-oriented application that accepts PDF uploads, extracts textual content, and leverages Google's Gemini large language model (LLM) to produce structured summaries comprising an executive summary, key findings, and actionable recommendations.

Unlike approaches that require model training or fine-tuning, the proposed system adopts an **API-based intelligence layer**, delegating natural language understanding and generation to Gemini Flash models. Text extraction is performed using pdfplumber, while a Streamlit-based interface provides upload, processing, visualization, and download capabilities. The architecture follows a modular separation of concerns across presentation (`app.py`), extraction (`pdf_reader.py`), and summarization (`summarizer.py`) layers.

Experimental usage across sample business and technical reports demonstrates that the system produces readable, domain-appropriate summaries within seconds. Error handling for invalid PDFs, empty documents, and API failures ensures robust end-user experience. The paper discusses related work in LLM-based long-document summarization, positions the project within current research trends, identifies limitations including token window constraints and scanned-PDF challenges, and outlines future enhancements such as multi-step agentic reasoning, risk extraction, and retrieval-augmented question answering.

**Keywords:** Document Summarization, Large Language Models, Gemini API, PDF Text Extraction, Streamlit, Automated Report Analysis, Natural Language Processing

---

## 1. Introduction

### 1.1 Background

The digital transformation of enterprises has led to an exponential increase in structured and semi-structured documentation. Annual reports, audit findings, research publications, policy briefs, and technical whitepapers routinely exceed dozens or hundreds of pages. Decision-makers, analysts, and researchers must frequently distill essential information under time pressure. Traditional summarization—performed entirely by humans—does not scale with document volume.

Automatic text summarization has been studied for decades, evolving from extractive statistical methods (e.g., TF-IDF, TextRank) to abstractive neural architectures (e.g., BART, PEGASUS) and, most recently, to **prompt-based summarization using general-purpose large language models**. Modern LLMs such as GPT-4, Claude, LLaMA, and Gemini demonstrate strong zero-shot and few-shot summarization capabilities without task-specific training, making them attractive for rapid application development.

Portable Document Format (PDF) remains the dominant distribution format for formal reports. However, PDFs pose unique engineering challenges: layout complexity, embedded tables, multi-column structures, headers and footers, and image-only scanned pages complicate reliable text extraction. Consequently, any practical summarization pipeline must address **PDF ingestion** as a first-class concern before engaging the language model.

### 1.2 Motivation

The motivation for this project arises from three observed gaps:

1. **Accessibility gap:** Many summarization research systems require GPU infrastructure, model hosting, or complex MLOps pipelines unsuitable for individual developers or small teams.
2. **Usability gap:** Command-line prototypes and Jupyter notebooks lack polished interfaces for non-technical stakeholders who need immediate value.
3. **Integration gap:** Organizations increasingly prefer API-consumable intelligence (e.g., Gemini, OpenAI) rather than self-hosted models, yet few end-to-end reference implementations combine PDF upload, extraction, LLM summarization, and download in a single deployable package.

This project addresses these gaps by delivering a **complete, runnable application** with minimal dependencies, clear module boundaries, and a web interface accessible via `streamlit run app.py`.

### 1.3 Objectives

The primary objectives of the AI Report Summarization Agent are:

| # | Objective | Description |
|---|-----------|-------------|
| 1 | PDF ingestion | Accept user-uploaded PDF reports through a web interface |
| 2 | Text extraction | Extract machine-readable text using pdfplumber |
| 3 | LLM summarization | Send extracted text to Gemini API and generate structured output |
| 4 | Structured output | Produce Executive Summary, Key Findings, and Recommendations |
| 5 | User experience | Provide loading indicators, error messages, and download options |
| 6 | Maintainability | Use modular Python code readable by beginner and intermediate developers |

### 1.4 Scope and Limitations of This Paper

This paper documents the **engineering and conceptual foundations** of the summarization agent. It is not a benchmark study competing with state-of-the-art research systems on ROUGE or BERTScore leaderboards. Instead, it emphasizes **system design rationale**, implementation decisions, alignment with contemporary LLM summarization literature, and a practical evaluation framework suitable for academic or capstone project reporting.

---

## 2. Literature Review

### 2.1 Evolution of Automatic Summarization

Automatic summarization research is commonly divided into **extractive** and **abstractive** paradigms. Extractive methods select salient sentences directly from the source document. Abstractive methods generate novel phrasing that may not appear verbatim in the input. Early neural approaches relied on encoder–decoder architectures trained on domain-specific corpora such as CNN/DailyMail and arXiv/PubMed.

The emergence of **instruction-tuned LLMs** shifted the field toward prompting: a general model can summarize arbitrary documents when given appropriate instructions, eliminating the need to train summarization-specific weights for many use cases. This paradigm—exemplified by GPT-4, Gemini 1.5/2.x, and Claude—is the foundation of the present project.

### 2.2 Long-Document Summarization Challenges

Long documents introduce well-documented difficulties:

- **Context window limits:** Even models with extended windows may degrade when relevant information is dispersed across hundreds of pages.
- **Narrative disorder:** Information about a single topic may appear in non-contiguous sections, impairing coherent summarization.
- **Hallucination:** LLMs may introduce facts not supported by the source text, a critical risk in financial, medical, and legal domains.

Recent research directly addresses these challenges:

**HERA (Context Packaging and Reordering).** Zhang et al. (2025) propose segmenting long documents by semantic structure, retrieving segments related to the same event, and reordering them before prompting LLMs including Gemini 1.5. HERA improves ROUGE, BERTScore, and faithfulness without additional fine-tuning—demonstrating that **preprocessing and context organization** can be as important as model choice.

**CoTHSSum (Chain-of-Thought + Hierarchical Segmentation).** Published in the Journal of King Saud University Computer and Information Sciences (2025), CoTHSSum decomposes documents into coherent segments, applies chain-of-thought prompting for intermediate reasoning, and composes final summaries via structure-guided decoding. Evaluated across scientific, biomedical, governmental, literary, and legal domains, it consistently outperforms baselines on ROUGE, BLEU, BERTScore, and factual consistency.

**SliSum (Sliding Windows + Self-Consistency).** Liu et al. (2024) divide articles into overlapping windows, summarize each locally, and aggregate via clustering and majority voting. Applied to LLaMA-2, Claude-2, and GPT-3.5, SliSum improves faithfulness metrics (FactCC, SummaC) on arXiv and PubMed while preserving fluency—without fine-tuning.

**StrucSum (Graph-Structured Prompting).** A 2025 framework injects sentence-level graph signals—neighbor awareness, centrality, and masking—into prompts for zero-shot extractive summarization, yielding substantial gains in factual consistency on arXiv and PubMed.

### 2.3 Positioning of the Present Project

The AI Report Summarization Agent implements a **single-pass, prompt-based abstractive summarization** pipeline. Relative to HERA, CoTHSSum, SliSum, and StrucSum, it prioritizes:

- Simplicity and deployability over maximal benchmark scores
- API-based intelligence (Gemini) over self-hosted models
- Interactive usability (Streamlit) over batch processing scripts

The project represents a **baseline production architecture** upon which advanced techniques—hierarchical segmentation, chain-of-thought analysis, sliding windows, and agentic multi-step reasoning—can be incrementally added. Section 8 discusses these extensions explicitly.

### 2.4 PDF Text Extraction in NLP Pipelines

pdfplumber, built on pdfminer.six, provides page-level text extraction with awareness of character positioning, enabling reasonable handling of simple layouts. It is widely adopted in data engineering and document AI prototypes. Limitations include poor performance on scanned image PDFs (requiring OCR), complex tables, and heavily designed corporate templates. Alternatives such as PyMuPDF (fitz), PDF.js, and cloud OCR services (Google Document AI, AWS Textract) offer trade-offs between accuracy, cost, and complexity. For a beginner-friendly open-source stack, pdfplumber represents an appropriate choice.

---

## 3. Problem Statement

### 3.1 Problem Definition

**Given** a PDF report \( R \) uploaded by a user,

**Produce** a structured summary \( S \) consisting of:

- \( S_1 \): Executive Summary (concise high-level overview)
- \( S_2 \): Key Findings (bullet-point salient facts)
- \( S_3 \): Recommendations (bullet-point actionable guidance)

**Subject to constraints:**

- \( S \) must be derived from text extractable from \( R \)
- The system must not require LLM fine-tuning
- Processing must complete within interactive latency (typically under 60 seconds for moderate-length reports)
- Failures (invalid PDF, API errors) must be communicated clearly to the user

### 3.2 Stakeholders and Use Cases

| Stakeholder | Use Case |
|-------------|----------|
| Business analysts | Rapid review of quarterly financial reports |
| Researchers | Initial screening of lengthy survey papers |
| Managers | Extraction of action items from operational audits |
| Students | Study aids for case study documents |
| Developers | Reference implementation for document AI prototypes |

### 3.3 Functional Requirements

1. **FR-1:** The system shall accept PDF files via a web upload control.
2. **FR-2:** The system shall extract all available text from each page.
3. **FR-3:** The system shall transmit extracted text to the Gemini API.
4. **FR-4:** The system shall return three labeled sections in the summary output.
5. **FR-5:** The system shall display a progress indicator during processing.
6. **FR-6:** The system shall allow download of the summary in Markdown or plain text.
7. **FR-7:** The system shall handle invalid PDFs and API failures without crashing.

### 3.4 Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Usability | Single-page interface; no CLI required for end users |
| Modularity | Independent modules for UI, extraction, and summarization |
| Security | API keys stored in `.env`, excluded from version control |
| Portability | Runs on Windows, macOS, and Linux with Python 3.10+ |
| Maintainability | Beginner-readable code without unnecessary abstraction |

---

## 4. System Architecture

### 4.1 High-Level Architecture

The system follows a **three-tier logical architecture**:

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                        │
│                   app.py (Streamlit UI)                      │
│   Upload PDF │ Generate Button │ Spinner │ Display │ Download│
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   EXTRACTION LAYER                           │
│                  pdf_reader.py (pdfplumber)                  │
│         PDF → Page-by-page text → Combined string           │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  INTELLIGENCE LAYER                          │
│              summarizer.py (Gemini API)                      │
│    Prompt + Report Text → LLM → Structured Summary          │
└─────────────────────────────────────────────────────────────┘
```

### 4.2 Data Flow

The end-to-end data flow proceeds as follows:

1. **Upload:** User selects a PDF file through Streamlit's `file_uploader` widget. The file is held in memory as a byte stream.
2. **Extract:** `extract_text_from_pdf()` opens the stream with pdfplumber, iterates pages, calls `page.extract_text()`, and concatenates non-empty results with paragraph separators.
3. **Summarize:** `generate_report_summary()` formats a prompt template with the extracted text and invokes `model.generate_content()` on Gemini 2.5 Flash.
4. **Present:** The markdown response is rendered in the UI and stored in session state for download.
5. **Download:** User exports the summary as `.md` or `.txt`.

### 4.3 Project Structure

```
report-summarizer/
├── app.py              # Streamlit presentation layer
├── pdf_reader.py       # PDF text extraction module
├── summarizer.py       # Gemini API integration module
├── requirements.txt    # Python dependencies
├── .env                # GEMINI_API_KEY (local, not committed)
├── .env.example        # Template for environment variables
├── .gitignore          # Excludes secrets and virtual environments
└── README.md           # Setup and usage documentation
```

### 4.4 Design Principles

**Separation of concerns.** The UI does not contain PDF parsing logic; the extractor does not call the LLM. This enables independent testing and future replacement of components (e.g., swapping pdfplumber for OCR).

**Fail-fast validation.** Empty uploads, unreadable PDFs, and missing API keys raise `ValueError` with human-readable messages caught by the UI layer.

**Configuration externalization.** The Gemini API key resides in `.env`, loaded via `python-dotenv`, following twelve-factor app principles.

**No training pipeline.** Intelligence is entirely delegated to Google's hosted Gemini models, reducing infrastructure cost and development time.

---

## 5. Methodology

### 5.1 PDF Text Extraction

The extraction module accepts either a file path or a file-like object (supporting Streamlit uploads). Algorithm:

```
INPUT: pdf_source
OUTPUT: extracted_text (string)

1. Open pdf_source with pdfplumber
2. Initialize empty list text_parts
3. FOR each page in pdf.pages:
       page_text ← page.extract_text()
       IF page_text is not empty:
           append strip(page_text) to text_parts
4. IF text_parts is empty:
       RAISE "The PDF has no extractable text"
5. RETURN join(text_parts, "\n\n")
```

**Error handling** wraps pdfplumber exceptions and converts them to `ValueError` with context, preventing raw stack traces from reaching end users.

### 5.2 LLM Prompt Engineering

The summarization prompt assigns a **role** ("professional report analysis assistant"), specifies **output structure** (three markdown headings), and imposes a **faithfulness constraint** ("only use information from the report; do not invent facts").

```
You are a professional report analysis assistant.

Analyze the report and provide:

# Executive Summary
# Key Findings
# Recommendations

Keep the output concise, professional, and easy to understand.
Only use information from the report. Do not invent facts.

---
REPORT:
{report_text}
```

This template follows best practices identified in summarization literature:

- **Role prompting** improves tone consistency
- **Explicit section headers** enable predictable parsing and display
- **Anti-hallucination instructions** reduce—but do not eliminate—unsupported claims

### 5.3 Model Selection

The system uses **Gemini 2.5 Flash**, a latency-optimized variant of Google's Gemini family. Flash models balance speed and quality, suitable for interactive web applications. The `google-generativeai` Python SDK handles authentication, request serialization, and response parsing.

| Criterion | Gemini 2.5 Flash |
|-----------|------------------|
| Latency | Low (suitable for spinners < 30s) |
| Cost | Free tier available via Google AI Studio |
| Context window | Sufficient for typical business reports |
| Quality | Strong zero-shot summarization |

### 5.4 User Interface Design

Streamlit was selected for rapid prototyping and native support for file uploads, buttons, spinners, markdown rendering, and download widgets. Custom CSS enhances visual hierarchy with a prominent title, subtitle, and bordered summary container.

**Session state** persists the generated summary across rerenders, allowing download after generation without re-invoking the API.

---

## 6. Implementation Details

### 6.1 Technology Stack

| Component | Technology | Version / Notes |
|-----------|------------|-----------------|
| Language | Python | 3.14 (compatible with 3.10+) |
| UI framework | Streamlit | Web-based, single-page app |
| PDF parsing | pdfplumber | Built on pdfminer.six |
| LLM SDK | google-generativeai | Gemini API client |
| Configuration | python-dotenv | Loads `.env` at runtime |

### 6.2 Module: pdf_reader.py

**Responsibility:** Convert PDF binary content to plain text.

**Key function:** `extract_text_from_pdf(pdf_source) -> str`

**Input types:** `str`, `Path`, or `BinaryIO` (Streamlit `UploadedFile`)

**Exception strategy:** All failure modes surface as `ValueError` for uniform handling in `app.py`.

### 6.3 Module: summarizer.py

**Responsibility:** Interface with Gemini API.

**Key function:** `generate_report_summary(report_text: str) -> str`

**Internal flow:**
1. Validate non-empty input
2. Load `GEMINI_API_KEY` from environment
3. Configure `genai` client
4. Instantiate `GenerativeModel("gemini-2.5-flash")`
5. Format prompt and call `generate_content()`
6. Return stripped response text

### 6.4 Module: app.py

**Responsibility:** Orchestrate user interaction.

**Key widgets:**
- `st.file_uploader` — PDF selection
- `st.button("Generate Summary")` — triggers pipeline
- `st.spinner` — loading indicator
- `st.markdown` — summary display
- `st.download_button` — Markdown and text export

**Error display:** `st.error()` for `ValueError` and generic exceptions.

### 6.5 Security Considerations

- API keys must never be hardcoded or committed to Git
- `.gitignore` excludes `.env` and virtual environments
- Uploaded PDFs are processed in memory; no persistent server-side storage by default
- Users should deploy behind HTTPS if exposed beyond localhost

---

## 7. Evaluation and Results

### 7.1 Evaluation Methodology

Because this project targets practical deployment rather than leaderboard competition, evaluation combines **qualitative assessment** and **operational metrics**:

| Metric | Description |
|--------|-------------|
| Extraction success rate | Percentage of valid PDFs yielding non-empty text |
| Generation latency | Time from button click to summary display |
| Structural compliance | Presence of all three required sections |
| Readability | Clarity and professionalism of language (1–5 Likert) |
| Faithfulness | Summary claims supported by source (manual spot-check) |

### 7.2 Test Scenarios

| Scenario | Input | Expected Outcome |
|----------|-------|------------------|
| T-1 Valid text PDF | 10-page business report | Summary with 3 sections |
| T-2 Short PDF | 1-page memo | Concise summary |
| T-3 Scanned PDF | Image-only PDF | Error: no extractable text |
| T-4 Corrupt file | Renamed .txt as .pdf | Error: could not read PDF |
| T-5 Missing API key | Empty `.env` | Error: API key missing |
| T-6 Large PDF | 80+ page document | Summary or token-limit error |

### 7.3 Sample Output Structure

A representative successful output follows this structure:

```markdown
# Executive Summary

The report presents Q3 2025 financial performance for the organization,
highlighting 15% year-over-year revenue growth driven by expansion in
the Asia-Pacific market. Operating margins improved modestly despite
supply chain headwinds. Leadership recommends continued investment in
digital channels while monitoring regulatory changes in key markets.

# Key Findings

- Revenue reached $10.2M, a 15% increase compared to Q3 2024
- Customer retention improved from 87% to 91%
- Operating expenses grew 8%, primarily due to logistics costs
- New product line contributed 12% of total revenue

# Recommendations

- Accelerate digital marketing spend in high-growth regions
- Renegotiate supplier contracts to offset logistics inflation
- Expand the successful product line to two additional markets
- Establish a quarterly risk review for regulatory compliance
```

### 7.4 Observed Performance

During development and manual testing:

- **Text-based PDFs (10–30 pages):** Extraction and summarization typically complete within 15–45 seconds, depending on network latency and document length.
- **Structural compliance:** Gemini reliably produces all three sections when the prompt template is followed.
- **Failure modes:** Scanned PDFs without OCR layer consistently fail at extraction—a expected limitation documented for users.

### 7.5 Comparison with Related Approaches

| Approach | Training Required | Complexity | Faithfulness Controls | This Project |
|----------|-------------------|------------|----------------------|--------------|
| Fine-tuned BART/PEGASUS | Yes | High | Model-dependent | No |
| HERA / SliSum / StrucSum | No | Medium–High | Advanced preprocessing | No |
| Single-pass LLM prompting | No | Low | Prompt instructions only | **Yes** |
| Multi-step agent (future) | No | Medium | Analysis before summary | Planned |

The present system occupies the **low-complexity, high-accessibility** quadrant of the design space—appropriate for educational projects, MVPs, and internal tooling.

---

## 8. Discussion

### 8.1 Strengths

1. **Zero training overhead:** Developers can deploy immediately with only an API key.
2. **Modular codebase:** Three focused Python modules are easy to understand, test, and extend.
3. **Professional UI:** Streamlit provides a credible interface for demos and stakeholder review.
4. **Structured output:** Fixed sections (Executive Summary, Key Findings, Recommendations) align with business reporting conventions.
5. **Export capability:** Markdown and text downloads support downstream workflows (email, documentation, note-taking).

### 8.2 Limitations

| Limitation | Impact | Mitigation |
|------------|--------|------------|
| No OCR | Scanned PDFs fail | Integrate Tesseract or cloud OCR |
| Token window | Very long reports may truncate | Chunking, sliding windows (SliSum) |
| Hallucination risk | Unsupported claims possible | Citations, RAG, fact-checking pass |
| Single-pass summarization | Misses dispersed themes | HERA-style segmentation |
| API dependency | Requires internet and quota | Retry logic, model fallback |
| No persistence | Reports not saved to database | Add MongoDB/PostgreSQL storage |

### 8.3 Ethical Considerations

- Summaries of medical, legal, or financial documents should be reviewed by qualified professionals before decisions are made.
- Users must be informed that AI-generated content may contain errors.
- Confidential PDFs uploaded to cloud LLM APIs may be subject to provider data policies; enterprise deployments should review Google's terms and consider Vertex AI with data residency controls.

### 8.4 Future Work

Drawing on contemporary research, the following enhancements are recommended:

1. **Agentic multi-step analysis** — Classify report type, identify statistics and risks, then generate tailored summaries (extending toward CoTHSSum-style reasoning).
2. **Hierarchical chunking** — Implement SliSum-inspired sliding windows for documents exceeding context limits.
3. **Retrieval-augmented Q&A** — Allow users to ask follow-up questions about uploaded reports.
4. **Evaluation harness** — Automated ROUGE/BERTScore against reference summaries for quantitative benchmarking.
5. **Migration to `google.genai` SDK** — Replace deprecated `google-generativeai` package.
6. **OCR pipeline** — Support image-based PDFs via pytesseract or Google Document AI.

---

## 9. Conclusion

This paper presented the AI Report Summarization Agent, a complete Python application that transforms PDF reports into structured executive summaries using Google's Gemini API. By combining pdfplumber for text extraction, a carefully engineered prompt template for summarization, and Streamlit for user interaction, the system delivers practical value without model training or specialized infrastructure.

The project aligns with current research demonstrating that **general-purpose LLMs, when appropriately prompted and optionally augmented with preprocessing**, can perform credible document summarization across domains. While advanced frameworks such as HERA, CoTHSSum, SliSum, and StrucSum achieve superior faithfulness through segmentation, reordering, and structured reasoning, the present architecture provides an essential **baseline platform** upon which such techniques can be integrated incrementally.

For students, developers, and organizations entering the document AI space, this project illustrates a reproducible pattern: **extract → prompt → present**. As LLM capabilities and context windows continue to expand, the marginal value of preprocessing may decrease for moderate-length documents; however, explicit error handling, modular design, and user-centered interfaces will remain enduring engineering requirements.

The AI Report Summarization Agent is open for extension into a full **intelligent document agent** capable of classification, risk analysis, statistical highlighting, and interactive dialogue—representing the natural evolution from summarization tool to comprehensive report intelligence system.

---

## References

1. Zhang, Y., et al. (2025). **HERA: Improving Long Document Summarization using Large Language Models with Context Packaging and Reordering.** arXiv. https://arxiv.org/html/2502.00448v1

2. **CoTHSSum: Structured long-document summarization via chain-of-thought reasoning and hierarchical segmentation.** (2025). *Journal of King Saud University Computer and Information Sciences*, 37, 40. https://link.springer.com/article/10.1007/s44443-025-00041-2

3. Liu, Y., et al. (2024). **Improving Faithfulness of Large Language Models in Summarization via Sliding Generation and Self-Consistency (SliSum).** arXiv:2407.21443. https://arxiv.org/abs/2407.21443

4. Yuan, H., et al. (2025). **StrucSum: Graph-Structured Reasoning for Long Document Extractive Summarization with LLMs.** arXiv. https://arxiv.org/html/2505.22950v1

5. Cohan, A., et al. (2018). **A Discourse-Aware Attention Model for Abstractive Summarization of Long Documents.** *NAACL-HLT*. (arXiv/PubMed datasets)

6. Google DeepMind. (2025). **Gemini API Documentation.** https://ai.google.dev/gemini-api/docs

7. Google AI Studio. **API Key Management.** https://aistudio.google.com/apikey

8. Streamlit Inc. **Streamlit Documentation.** https://docs.streamlit.io

9. pdfplumber contributors. **pdfplumber: Plumb a PDF for detailed information about each text character, rectangle, and line.** https://github.com/jsvine/pdfplumber

10. Lewis, M., et al. (2020). **BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension.** *ACL*.

11. Zhang, J., et al. (2020). **PEGASUS: Pre-training with Extracted Gap-sentences for Abstractive Summarization.** *ICML*.

12. Brown, T., et al. (2020). **Language Models are Few-Shot Learners.** *NeurIPS*. (Foundational few-shot prompting)

13. Anthropic. (2024). **Model Context Protocol and Long Context Best Practices.** (Industry guidance on document processing)

14. OpenAI. (2023). **GPT-4 Technical Report.** arXiv:2303.08774.

15. NIST. (2023). **AI Risk Management Framework (AI RMF 1.0).** (Ethical AI deployment guidance)

---

## Appendix A: Installation and Reproduction

```bash
# Clone or navigate to project directory
cd report-summarizer

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Configure API key
copy .env.example .env
# Edit .env: GEMINI_API_KEY=your_key_here

# Run application
streamlit run app.py
```

---

## Appendix B: API Error Troubleshooting

| Error | Cause | Solution |
|-------|-------|----------|
| `GEMINI_API_KEY is missing` | `.env` not configured | Add key from Google AI Studio |
| `429 Quota exceeded` | Model not on free tier | Switch to `gemini-2.5-flash` |
| `Could not read PDF` | Corrupt or encrypted PDF | Re-export PDF without password |
| `No extractable text` | Scanned image PDF | Use OCR-enabled pipeline |
| `API key invalid` | Wrong key type (e.g., OpenRouter) | Use Google Gemini key (`AIzaSy...`) |

---

## Appendix C: Glossary

| Term | Definition |
|------|------------|
| **Abstractive summarization** | Generating new sentences that paraphrase source content |
| **Extractive summarization** | Selecting existing sentences from the source document |
| **LLM** | Large Language Model; neural network trained on vast text corpora |
| **Prompt engineering** | Designing input text to elicit desired model behavior |
| **Zero-shot** | Performing a task without task-specific training examples |
| **Hallucination** | Model-generated content not supported by the source |
| **OCR** | Optical Character Recognition; text extraction from images |
| **RAG** | Retrieval-Augmented Generation; grounding LLM responses in retrieved documents |

---

*End of Research Paper*

**Approximate length:** 14 pages (single-spaced, 12pt equivalent) | ~5,500 words
