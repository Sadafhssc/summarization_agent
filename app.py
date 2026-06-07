"""AI Report Summarization Agent — Streamlit application."""

import streamlit as st

from pdf_reader import extract_text_from_pdf
from summarizer import generate_report_summary

st.set_page_config(
    page_title="AI Report Summarization Agent",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CUSTOM_CSS = """
<style>
    .main-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.25rem;
        color: #1e293b;
    }
    .subtitle {
        font-size: 1.05rem;
        color: #64748b;
        margin-bottom: 2rem;
    }
    .summary-box {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-top: 1rem;
    }
    .stDownloadButton button {
        border-radius: 8px;
    }
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

st.markdown('<p class="main-title">AI Report Summarization Agent</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Upload a PDF report and generate an executive summary, '
    "key findings, and recommendations powered by Gemini.</p>",
    unsafe_allow_html=True,
)

if "summary" not in st.session_state:
    st.session_state.summary = ""
if "source_filename" not in st.session_state:
    st.session_state.source_filename = "report"

col_upload, col_action = st.columns([3, 1])

with col_upload:
    uploaded_file = st.file_uploader(
        "Upload PDF report",
        type=["pdf"],
        help="Select a PDF file to analyze.",
    )

with col_action:
    st.write("")
    st.write("")
    generate_clicked = st.button("Generate Summary", type="primary", use_container_width=True)

if uploaded_file is not None:
    st.success(f"Ready to analyze: **{uploaded_file.name}**")
    st.session_state.source_filename = uploaded_file.name.replace(".pdf", "").replace(".PDF", "")

if generate_clicked:
    if uploaded_file is None:
        st.warning("Please upload a PDF report before generating a summary.")
    else:
        with st.spinner("Extracting text and generating summary with Gemini..."):
            try:
                report_text = extract_text_from_pdf(uploaded_file)

                with st.expander("Preview extracted text", expanded=False):
                    preview = report_text[:3000]
                    if len(report_text) > 3000:
                        preview += "\n\n... (truncated)"
                    st.text(preview)

                summary = generate_report_summary(report_text)
                st.session_state.summary = summary

            except ValueError as error:
                st.session_state.summary = ""
                st.error(str(error))
            except Exception as error:
                st.session_state.summary = ""
                st.error(f"An unexpected error occurred: {error}")

if st.session_state.summary:
    st.markdown("### Summary")
    st.markdown('<div class="summary-box">', unsafe_allow_html=True)
    st.markdown(st.session_state.summary)
    st.markdown("</div>", unsafe_allow_html=True)

    download_col1, download_col2 = st.columns(2)
    base_name = st.session_state.source_filename or "report"

    with download_col1:
        st.download_button(
            label="Download as Markdown",
            data=st.session_state.summary,
            file_name=f"{base_name}_summary.md",
            mime="text/markdown",
            use_container_width=True,
        )

    with download_col2:
        st.download_button(
            label="Download as Text",
            data=st.session_state.summary,
            file_name=f"{base_name}_summary.txt",
            mime="text/plain",
            use_container_width=True,
        )
