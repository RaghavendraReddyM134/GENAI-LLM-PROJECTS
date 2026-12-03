# LangChain Projects

This folder contains hands-on Python projects exploring LangChain, local LLM integration, text processing, semantic similarity, and Retrieval-Augmented Generation (RAG).

## Technologies

- Python
- LangChain
- Ollama
- Llama 3.1
- Streamlit
- spaCy

## Projects

### 1. Local LLM with LangChain

**File:** `localllmwithlangchain.py`

Explores integrating a locally hosted language model with LangChain.

Key learning concepts:
- Connecting to local LLMs using Ollama.
- Working with LangChain model integrations.
- Understanding prompt templates.
- Generating responses from user input.

### 2. Text Summarizer with Chunking

**File:** `TextSummarizerwithChunking.py`

Explores processing long text by dividing it into smaller chunks before sending it to an LLM.

Key learning concepts:
- Text splitting.
- Chunk size and chunk overlap.
- RecursiveCharacterTextSplitter.
- Summarizing long documents.

### 3. RAG Project

**File:** `RAGPROJECT.py`

A basic Retrieval-Augmented Generation implementation.

The application follows these stages:

1. Accept long-form text.
2. Split the content into smaller chunks.
3. Compare the user's question with available chunks.
4. Retrieve relevant content.
5. Pass the retrieved context and question to the local LLM.
6. Generate an answer using the retrieved context.

Key learning concepts:
- Retrieval and generation.
- Context-based question answering.
- Semantic similarity.
- Local LLM integration.

### 4. Similarity Using spaCy

**File:** `Similarityusingspacy.py`

Explores comparing text using spaCy's NLP capabilities and semantic similarity.

Key learning concepts:
- spaCy language models.
- Text similarity.
- NLP document processing.
- Comparing text representations.

## Installation

Create and activate a virtual environment from this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Download the spaCy model used by the similarity projects:

```bash
python -m spacy download en_core_web_md
```

## Ollama Setup

Install Ollama and download the local model:

```bash
ollama pull llama3.1
```

Start Ollama:

```bash
ollama run llama3.1
```

## Running the Applications

Run a Streamlit application:

```bash
streamlit run TextSummarizerwithChunking.py
```

For other projects, use their respective filenames:

```bash
streamlit run RAGPROJECT.py
```

```bash
streamlit run localllmwithlangchain.py
```

Check each script before running it to confirm whether it uses Streamlit or standard Python execution.

## Future Improvements

- Integrate Chroma or FAISS vector databases.
- Add PDF document ingestion.
- Implement metadata-based retrieval.
- Add document citations and source references.
- Improve retrieval using dedicated embedding models.
- Evaluate retrieval accuracy and answer quality.

---

Part of my hands-on learning journey in Generative AI and Large Language Models.
