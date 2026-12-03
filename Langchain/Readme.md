# LangChain and Local LLM Projects

A collection of practical Python applications exploring LangChain, Ollama, Llama 3.1, Retrieval-Augmented Generation (RAG), semantic similarity, text embeddings, and text chunking.

These projects demonstrate how to integrate locally hosted Large Language Models (LLMs) with Python applications and process long-form documents efficiently.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | LLM integration and prompt orchestration |
| Ollama | Running LLMs locally |
| Llama 3.1 | Language model |
| Streamlit | Interactive user interface |
| spaCy | NLP and semantic similarity |
| NumPy | Numerical operations |
| LangChain Text Splitters | Splitting long documents into chunks |

## Project 1: Local LLM with LangChain

**File:** `localllmwithlangchain.py`

### Objective

Build an interactive programming assistant using a locally hosted Llama 3.1 model.

The application accepts a user's programming question and generates a beginner-friendly response using a predefined prompt template.

### Application Workflow

1. User enters a programming question in Streamlit.
2. Ollama initializes the local Llama 3.1 model.
3. PromptTemplate structures the user's question.
4. The prompt is passed to the LLM.
5. StrOutputParser extracts the generated response as a string.
6. Streamlit displays the response.

### Key Components

- `OllamaLLM`: Connects LangChain to the local Ollama model.
- `PromptTemplate`: Defines the instructions and question format.
- `StrOutputParser`: Converts the model output into a string.
- LCEL pipeline: Connects the components using the pipe operator.

### Prompt Instructions

The assistant is instructed to:
- Use simple English.
- Explain logic step by step.
- Provide clean Python code.
- Explain code line by line.
- Show examples and outputs.
- Explain time and space complexity.

### LangChain Pipeline

`PromptTemplate → OllamaLLM → StrOutputParser`

### Execution

```bash
streamlit run localllmwithlangchain.py
```

---

## Project 2: RAG Question Answering System

**File:** `RAGPROJECT.py`

### Objective

Build a basic Retrieval-Augmented Generation application that answers questions based on a user-provided long document or story.

Instead of directly sending the entire document to the LLM, the application splits the document into smaller chunks and retrieves relevant content using spaCy semantic similarity.

### Application Workflow

**Step 1: Document Input**

The user provides a long document using the Streamlit text area.

**Step 2: Text Chunking**

`RecursiveCharacterTextSplitter` divides the document into smaller chunks.

Configuration:
- Chunk size: 1000 characters
- Chunk overlap: 150 characters

**Step 3: Semantic Similarity**

- The user's question is processed using spaCy.
- Every document chunk is processed using spaCy.
- The question and chunks are compared using the similarity method.
- Similarity scores are stored.

**Step 4: Retrieval**

The chunks are sorted by similarity score in descending order.

The current implementation selects all sorted chunks using `ordered_chunks[:len(chunks)]`.

**Step 5: Context Construction**

The retrieved chunks are combined into a context string.

**Step 6: Answer Generation**

The context and question are passed to the Ollama Llama 3.1 model using a LangChain prompt template.

The prompt instructs the model to answer using the supplied context.

**Step 7: Display Answer**

The generated answer is displayed in Streamlit.

### Architecture

`Document → Chunking → spaCy Similarity → Retrieval → Context → Ollama LLM → Answer`

### Technologies

- Streamlit
- LangChain
- spaCy
- RecursiveCharacterTextSplitter
- Ollama
- Llama 3.1

### Execution

```bash
streamlit run RAGPROJECT.py
```

---

## Project 3: Text Embeddings and Semantic Similarity Using spaCy

**File:** `Similarityusingspacy.py`

### Objective

Understand how text documents can be converted into numerical vector representations and compared using semantic similarity.

This project also benchmarks the processing time to understand the performance benefits of processing documents only once.

### Application Workflow

**Step 1: Load spaCy Model**

Load the `en_core_web_md` English language model.

**Step 2: Define Documents**

Two text documents are provided as input.

**Step 3: Generate Document Vectors**

spaCy processes each document and generates numerical vector representations.

**Step 4: Calculate Similarity**

The `document1.similarity(document2)` method calculates the similarity between the document vectors.

**Step 5: Benchmark Performance**

- Process both documents once.
- Perform a warm-up similarity calculation.
- Repeat similarity calculations 1000 times.
- Measure the total and average execution time.

**Step 6: Interpret Results**

The similarity score is interpreted using these thresholds:

| Score | Interpretation |
|---|---|
| 0.75 or above | High similarity |
| 0.40 to below 0.75 | Moderate similarity |
| 0 to below 0.40 | Relatively low similarity |
| Below 0 | Negative cosine similarity |

### Key Concepts

- NLP
- Word vectors
- Document embeddings
- Cosine similarity
- Performance benchmarking
- `time.perf_counter()`

### Execution

```bash
python Similarityusingspacy.py
```

### Important Note

This project uses spaCy's pretrained vectors and document similarity functionality. It is an NLP similarity experiment, not a vector database implementation.

---

## Project 4: Text Summarizer with Chunking

**File:** `TextSummarizerwithChunking.py`

### Objective

Build a long-text summarization application using LangChain, RecursiveCharacterTextSplitter, and Ollama.

The application splits long documents into smaller chunks, generates individual summaries, and combines those summaries into a final concise summary.

### Application Workflow

**Step 1: User Input**

The user pastes long-form text into Streamlit.

**Step 2: Initialize Local LLM**

Ollama initializes the Llama 3.1 model.

**Step 3: Configure Chunking**

The document is divided using RecursiveCharacterTextSplitter.

Configuration:
- Chunk size: 500 characters
- Chunk overlap: 100 characters
- Overlap percentage: 20%

**Step 4: Generate Individual Summaries**

Each chunk is passed through the summarization chain.

**Step 5: Store Summaries**

All individual summaries are stored in a Python list.

**Step 6: Combine Summaries**

The individual summaries are joined into one string.

**Step 7: Generate Final Summary**

A second prompt template instructs the LLM to combine the summaries, remove repeated information, and preserve important points.

**Step 8: Display Final Output**

The combined summary is displayed in Streamlit.

### Architecture

`Long Text → Chunking → Individual Summaries → Combine Summaries → Final Summary`

### Key Concepts

- Recursive character text splitting
- Chunk size and overlap
- Prompt templates
- LangChain LCEL
- Sequential LLM invocation
- Map-and-combine summarization approach

### Execution

```bash
streamlit run TextSummarizerwithChunking.py
```

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Ollama
- Llama 3.1 model

### 1. Clone the Repository

```bash
git clone https://github.com/RaghavendraReddyM134/GENAI-LLM-PROJECTS.git

cd GENAI-LLM-PROJECTS/Langchain
```

### 2. Create Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download spaCy Model

```bash
python -m spacy download en_core_web_md
```

### 5. Install and Run Ollama Model

```bash
ollama pull llama3.1
```

```bash
ollama run llama3.1
```

### 6. Run Applications

For Streamlit applications:

```bash
streamlit run localllmwithlangchain.py
```

```bash
streamlit run RAGPROJECT.py
```

```bash
streamlit run TextSummarizerwithChunking.py
```

For the semantic similarity script:

```bash
python Similarityusingspacy.py
```

---

## Learning Outcomes

- Integrating local LLMs with LangChain.
- Understanding PromptTemplate and LCEL.
- Using Ollama to run language models locally.
- Understanding document chunking and chunk overlap.
- Building a basic RAG pipeline.
- Implementing semantic similarity using spaCy.
- Generating summaries from long documents.
- Measuring processing time and optimizing repeated operations.

## Future Enhancements

- Vector database integration using Chroma or FAISS.
- Dedicated embedding models for retrieval.
- PDF and multiple-document ingestion.
- Top-K retrieval configuration.
- Source references and document citations.
- Retrieval and answer-quality evaluation.
- Conversational memory.

---

**Author:** Raghavendra Reddy M

**Repository:** [GenAI-LLM-Projects](https://github.com/RaghavendraReddyM134/GENAI-LLM-PROJECTS)
