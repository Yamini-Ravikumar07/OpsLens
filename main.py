import re
from docx import Document
import streamlit as st
from pypdf import PdfReader

from database.db import create_tables, insert_document
from document_processing.chunking import split_text
from document_processing.storage import save_uploaded_file
from embeddings.embedder import generate_embeddings
from embeddings.vectore_store import store_embeddings
from llm.generator import generate_answer
from retrieval.search import search_documents

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="OpsLens | Knowledge Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

create_tables()


# ==================================================
# PROFESSIONAL STYLING (MUTED SLATE / SAGE THEME)
# ==================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Main canvas: calm, low-glare slate-stone */
.stApp {
    background-color: #141918;
    color: #E3E8E5;
}

.block-container {
    max-width: 1180px;
    padding-top: 2.25rem;
    padding-bottom: 3.5rem;
}

/* Typography hierarchy with high contrast */
h1, h2, h3, h4, h5, h6 {
    color: #F0F4F2 !important;
    font-weight: 600 !important;
    letter-spacing: -0.015em;
}

p, li, label, span {
    color: #D6DDD9;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #D6DDD9 !important;
    line-height: 1.6;
}

[data-testid="stCaptionContainer"] {
    color: #9AA7A0 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #101413;
    border-right: 1px solid #242C29;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #EBF0ED !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #B8C4BE !important;
}

/* Hero header banner */
.opslens-hero {
    background: linear-gradient(135deg, #1B2421 0%, #161D1A 100%);
    border: 1px solid #2B3632;
    border-radius: 14px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}

.opslens-badge {
    display: inline-block;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #9FC2B3;
    background-color: #21312B;
    border: 1px solid #324A41;
    padding: 0.25rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.5rem;
}

.opslens-title {
    margin: 0 !important;
    font-size: 1.85rem !important;
    color: #F3F6F4 !important;
}

.opslens-subtitle {
    margin: 0.35rem 0 0 0 !important;
    color: #A7B5AE !important;
    font-size: 0.98rem;
}

/* Section headers */
.section-header {
    margin-top: 1.5rem;
    margin-bottom: 0.75rem;
}

.section-header h2,
.section-header h3 {
    margin: 0 0 0.2rem 0 !important;
}

/* Bordered container cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #1A201E !important;
    border: 1px solid #2B3531 !important;
    border-radius: 12px !important;
    padding: 0.35rem 0.45rem;
}

/* Text area */
.stTextArea textarea {
    background-color: #121715 !important;
    color: #EEF2F0 !important;
    border: 1px solid #323E39 !important;
    border-radius: 10px !important;
    caret-color: #9FC2B3 !important;
    font-size: 0.95rem !important;
    line-height: 1.55 !important;
}

.stTextArea textarea:focus {
    border-color: #6B9484 !important;
    box-shadow: 0 0 0 1px #6B9484 !important;
}

.stTextArea textarea::placeholder {
    color: #7D8C85 !important;
    opacity: 1 !important;
}

/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background-color: #141A18 !important;
    border: 1px dashed #44554E !important;
    border-radius: 10px !important;
    padding: 1.25rem !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #CBD5CF !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    background-color: #1F2724 !important;
    border: 1px solid #36443E !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] * {
    color: #EBF0ED !important;
    opacity: 1 !important;
}

/* Primary buttons */
.stButton button[kind="primary"] {
    background-color: #3E6B5C !important;
    color: #F4F7F5 !important;
    border: 1px solid #528272 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    padding: 0.55rem 1rem !important;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton button[kind="primary"]:hover {
    background-color: #4D7F6E !important;
    border-color: #699E8C !important;
}

/* Secondary buttons */
.stButton button:not([kind="primary"]) {
    background-color: #202825 !important;
    color: #DCE4DF !important;
    border: 1px solid #37453F !important;
    border-radius: 9px !important;
    font-weight: 500 !important;
}

.stButton button:not([kind="primary"]):hover {
    background-color: #28322E !important;
    border-color: #4D6058 !important;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #1C2924 !important;
    border: 1px solid #355046 !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] * {
    color: #DCEBE4 !important;
}

/* Status pills inside cards */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.8rem;
    font-weight: 600;
    padding: 0.25rem 0.65rem;
    border-radius: 999px;
    background-color: #21342C;
    color: #A6D0BE;
    border: 1px solid #355447;
}

.status-pill.idle {
    background-color: #222826;
    color: #A8B5AE;
    border-color: #36403C;
}

.meta-box {
    background-color: #141918;
    border: 1px solid #28322E;
    border-radius: 9px;
    padding: 0.7rem 0.85rem;
}

.meta-label {
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #8D9B94;
    margin-bottom: 0.2rem;
}

.meta-value {
    font-size: 1rem;
    font-weight: 600;
    color: #ECF1EE;
}

.answer-body {
    background-color: #141918;
    border-left: 3px solid #538474;
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.15rem;
    color: #E6ECE9;
    line-height: 1.65;
    white-space: pre-wrap;
}

/* Dividers */
hr {
    border-color: #26302C !important;
    margin: 1.25rem 0 !important;
}

/* Top toolbar */
[data-testid="stHeader"] {
    background-color: #141918 !important;
}

/* Footer */
.opslens-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
    color: #8C9A93;
    font-size: 0.85rem;
    padding-top: 0.25rem;
}
</style>
""",
    unsafe_allow_html=True,
)


# ==================================================
# SESSION STATE INITIALIZATION
# ==================================================

if "question" not in st.session_state:
    st.session_state.question = ""

if "answer" not in st.session_state:
    st.session_state.answer = ""

if "extracted_text" not in st.session_state:
    st.session_state.extracted_text = ""

if "document_path" not in st.session_state:
    st.session_state.document_path = None

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "document_filename" not in st.session_state:
    st.session_state.document_filename = ""

if "document_format" not in st.session_state:
    st.session_state.document_format = ""

if "document_size" not in st.session_state:
    st.session_state.document_size = 0


# ==================================================
# SESSION STATE FUNCTIONS
# ==================================================


def reset_document_state():
    st.session_state.extracted_text = ""
    st.session_state.question = ""
    st.session_state.answer = ""

    st.session_state.document_path = None
    st.session_state.chunks = []
    st.session_state.document_id = None

    st.session_state.document_filename = ""
    st.session_state.document_format = ""
    st.session_state.document_size = 0


def clear_everything():
    st.session_state.question = ""
    st.session_state.answer = ""


# ==================================================
# TEXT CLEANING
# ==================================================


def clean_text(raw_text):
    text = re.sub(r"\r\n?", "\n", raw_text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# ==================================================
# DOCUMENT TEXT EXTRACTION
# ==================================================


def extract_document_text(file):
    full_text = ""

    if str(file).lower().endswith(".pdf"):
        reader = PdfReader(str(file))

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                full_text += page_text + "\n"

    elif str(file).lower().endswith(".docx"):
        doc = Document(str(file))

        for para in doc.paragraphs:
            if para.text:
                full_text += para.text + "\n"

        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text:
                        full_text += cell.text + "|"

                full_text += "\n"

    return clean_text(full_text)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.markdown("## OpsLens")
    st.caption("Enterprise Knowledge Assistant")

    st.divider()

    st.markdown("### Workspace")
    st.markdown("• Document Ingestion & Indexing")
    st.markdown("• Semantic Q&A Retrieval")

    st.divider()

    st.markdown("### About")
    st.write(
        "OpsLens helps employees retrieve grounded answers "
        "from authorised organisational documents."
    )

    st.divider()

    st.markdown("### Stack")
    st.caption("Python · Streamlit")
    st.caption("Sentence Transformers · ChromaDB")
    st.caption("SQLite · Ollama")


# ==================================================
# MAIN HEADER
# ==================================================

doc_ready = bool(st.session_state.extracted_text)
status_badge = (
    '<span class="status-pill">● Document Indexed</span>'
    if doc_ready
    else '<span class="status-pill idle">○ Awaiting Document</span>'
)

st.markdown(
    f"""
    <div class="opslens-hero">
        <div>
            <div class="opslens-badge">Enterprise RAG Workspace</div>
            <h1 class="opslens-title">OpsLens</h1>
            <p class="opslens-subtitle">
                Search and verify answers across your authorised PDF and DOCX documents.
            </p>
        </div>
        <div>{status_badge}</div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# DOCUMENT WORKSPACE
# ==================================================

st.markdown(
    """
    <div class="section-header">
        <h3>1. Document Workspace</h3>
    </div>
    """,
    unsafe_allow_html=True,
)
st.caption("Upload and index a file before querying the knowledge base.")

upload_col, details_col = st.columns([1.35, 1], gap="large")


# --------------------------------------------------
# DOCUMENT UPLOAD
# --------------------------------------------------

with upload_col:
    with st.container(border=True):
        st.markdown("#### Upload Document")
        st.caption("Supported formats: PDF, DOCX")

        uploaded_file = st.file_uploader(
            "Choose a PDF or DOCX file",
            type=["pdf", "docx"],
            key="file_uploader",
            on_change=reset_document_state,
            label_visibility="collapsed",
        )

        if uploaded_file is not None:
            st.caption(f"Selected: **{uploaded_file.name}**")

            if st.button(
                "Process Document",
                type="primary",
                use_container_width=True,
            ):
                if st.session_state.document_path is None:
                    st.session_state.document_path = save_uploaded_file(
                        uploaded_file
                    )

                if st.session_state.document_id is None:
                    st.session_state.document_id = insert_document(
                        filename=uploaded_file.name,
                        file_path=st.session_state.document_path,
                        file_format=uploaded_file.name.split(".")[-1].lower(),
                        file_size=uploaded_file.size,
                    )

                text = extract_document_text(st.session_state.document_path)

                if not text:
                    st.session_state.extracted_text = ""
                    st.session_state.chunks = []

                    st.warning(
                        "The uploaded document is empty or could not be read."
                    )

                else:
                    with st.spinner("Chunking, embedding, and indexing document..."):
                        chunks = split_text(text)
                        embeddings = generate_embeddings(chunks)
                        stored_count = store_embeddings(
                            chunks=chunks,
                            embeddings=embeddings,
                            document_id=st.session_state.document_id,
                        )

                    st.session_state.extracted_text = text
                    st.session_state.chunks = chunks
                    st.session_state.document_filename = uploaded_file.name
                    st.session_state.document_format = (
                        uploaded_file.name.split(".")[-1].upper()
                    )
                    st.session_state.document_size = uploaded_file.size

                    st.success("Document processed successfully!")


# --------------------------------------------------
# DOCUMENT STATUS PANEL
# --------------------------------------------------

with details_col:
    with st.container(border=True):
        st.markdown("#### Document Status")

        if st.session_state.extracted_text:
            st.markdown(
                f"**{st.session_state.document_filename}**"
            )

            size_kb = st.session_state.document_size / 1024

            r1_c1, r1_c2 = st.columns(2)
            with r1_c1:
                st.markdown(
                    f"""
                    <div class="meta-box">
                        <div class="meta-label">Format</div>
                        <div class="meta-value">{st.session_state.document_format}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with r1_c2:
                st.markdown(
                    f"""
                    <div class="meta-box">
                        <div class="meta-label">Size</div>
                        <div class="meta-value">{size_kb:.2f} KB</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.write("")

            r2_c1, r2_c2 = st.columns(2)
            with r2_c1:
                st.markdown(
                    """
                    <div class="meta-box">
                        <div class="meta-label">Status</div>
                        <div class="meta-value">Completed</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        else:
            st.markdown("**No document indexed**")
            st.caption(
                "Upload a PDF or DOCX file on the left to inspect format, size, and chunk counts."
            )


# ==================================================
# QUESTION WORKSPACE
# ==================================================

st.divider()

st.markdown(
    """
    <div class="section-header">
        <h3>2. Ask a Question</h3>
    </div>
    """,
    unsafe_allow_html=True,
)
st.caption("Query specific policies, procedures, or technical notes from the active document.")

doc_processed = bool(st.session_state.extracted_text)

with st.container(border=True):
    user = st.text_area(
        "Your Question",
        height=115,
        placeholder="Example: How do I troubleshoot my company VPN?",
        key="question",
    )

    btn_col, spacer_col = st.columns([1, 2])
    with btn_col:
        submit_clicked = st.button(
            "Submit Question",
            type="primary",
            use_container_width=True,
        )

    if submit_clicked:
        if not doc_processed:
            st.warning("Please upload and process a document first.")

        elif not user.strip():
            st.warning("Please enter a question.")

        elif not st.session_state.document_id:
            st.warning("Please process the uploaded document again.")

        else:
            with st.spinner("Searching for relevant information..."):
                results = search_documents(
                    question=user,
                    document_id=st.session_state.document_id,
                    top_k=3,
                )

                retrieved_chunks = results["documents"][0]

                if not retrieved_chunks:
                    answer = (
                        "I couldn't find relevant information "
                        "in the uploaded document."
                    )
                else:
                    answer = generate_answer(user, retrieved_chunks)

                st.session_state.answer = answer


# ==================================================
# ANSWER DISPLAY
# ==================================================

if st.session_state.answer:
    st.divider()

    st.markdown(
        """
        <div class="section-header">
            <h3>3. Response</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown("#### OpsLens Answer")
        st.markdown(
            f'<div class="answer-body">{st.session_state.answer}</div>',
            unsafe_allow_html=True,
        )

        st.write("")
        st.button(
            "Clear Answer",
            on_click=clear_everything,
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div class="opslens-footer">
        <span>OpsLens · Enterprise AI Knowledge &amp; IT Support Assistant</span>
        <span>Grounded Document Retrieval</span>
    </div>
    """,
    unsafe_allow_html=True,
)
