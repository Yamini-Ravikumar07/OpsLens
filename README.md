# OpsLens – AI Knowledge & IT Support Assistant

OpsLens is a project I built to make it easier to find information inside company documents.

Imagine having multiple PDF and Word documents and needing to search through them every time you have a question. Instead of manually going through each file, OpsLens lets you upload a document and ask questions about its content in plain English.

It uses **Retrieval-Augmented Generation (RAG)** to find relevant information and a locally running AI model to generate an answer.

## What can it do?

- Upload PDF and DOCX documents.
- Extract text and split it into smaller chunks.
- Convert text into embeddings for semantic search.
- Find relevant information based on a user's question.
- Generate answers using a local LLM.
- Store document information in SQLite.
- Display everything through a Streamlit interface.

## How does it work?

The application follows a simple process:

1. Upload a PDF or DOCX file.
2. Extract the text from the document.
3. Split the text into smaller chunks.
4. Convert each chunk into an embedding using Sentence Transformers.
5. Store the embeddings and text in ChromaDB.
6. When a user asks a question, retrieve the three most relevant chunks.
7. Pass the retrieved information and question to Ollama.
8. Display the generated answer in the Streamlit application.

## Technologies Used

| Technology | How I used it |
|---|---|
| Python | Application development |
| Streamlit | Building the user interface |
| PyPDF | Reading PDF files |
| python-docx | Reading Word documents |
| Sentence Transformers | Generating text embeddings |
| ChromaDB | Storing and searching document vectors |
| Ollama | Running the language model locally |
| Llama 3.2 3B | Generating answers |
| SQLite | Managing document information |

## Project Structure

```text
OpsLens/
│
├── database/              # Document metadata
├── document_processing/   # File handling and chunking
├── embeddings/            # Embedding generation and storage
├── llm/                   # Answer generation
├── retrieval/             # Relevant document search
├── .streamlit/            # Streamlit configuration
│
├── main.py                # Main application
├── requirements.txt       # Project dependencies
└── README.md
```

## Run the Project Locally

**1. Clone the repository**

```bash
git clone https://github.com/Yamini-Ravikumar07/OpsLens.git
cd OpsLens
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Install Ollama**

Download Ollama from [ollama.com](https://ollama.com/).

Pull the model used by the project:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running locally.

**5. Start the application**

```bash
streamlit run main.py
```

## What I Learned

Building OpsLens helped me understand how different components of a RAG application work together.

Some of the concepts I worked with include:

- Text extraction and preprocessing.
- Document chunking and embeddings.
- Semantic search using vector databases.
- Connecting a local LLM with retrieved document context.
- Organising a Python project into separate modules.
- Working with SQLite and Streamlit.

## Current Limitations

- Scanned PDFs are not supported because OCR has not been implemented.
- Answer quality depends on the retrieved document content.
- The application does not currently include user authentication or role-based access control.
- The model may still generate incorrect answers, even when instructed to use the provided context.

## What's Next?

I would like to improve OpsLens by adding document version management, user authentication, OCR support, and better retrieval techniques.

---

**Built with Python, Streamlit, ChromaDB and Ollama.**
