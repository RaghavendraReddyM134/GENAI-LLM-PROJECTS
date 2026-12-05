# Generative AI & LLM Projects

A collection of hands-on projects exploring **Generative AI, Large Language Models (LLMs), LangChain, CrewAI, RAG, and local LLM applications** using Python.

This repository documents my practical learning journey in building AI-powered applications, experimenting with LLM integrations, and understanding AI agent orchestration.

## Technologies & Tools

- **Programming:** Python
- **LLM Frameworks:** LangChain, CrewAI
- **Local LLM Runtime:** Ollama
- **Models:** Llama 3.1
- **Application Development:** Streamlit
- **NLP:** spaCy
- **Concepts:** RAG, Text Chunking, Semantic Similarity, AI Agents, Task Orchestration

## Repository Projects

### 1. LangChain Projects

Hands-on implementations exploring LangChain and local LLM integration.

| Project | Description |
|---|---|
| Local LLM with LangChain | Integrating a locally hosted LLM with LangChain |
| Text Summarizer with Chunking | Splitting long text into manageable chunks for summarization |
| RAG Project | Retrieving relevant text chunks and generating answers using an LLM |
| Similarity using spaCy | Finding relevant text using semantic similarity |

[Explore LangChain Projects](./Langchain/README.md)

### 2. CrewAI Projects

Experiments with AI agents, tasks, and crew orchestration using local LLMs..

| Project | Description |
|---|---|
| Local LLM with CrewAI | Building a Streamlit application using a CrewAI agent powered by Ollama |

[Explore CrewAI Projects](./crewai/README.md)

### 3. Other Python Applications

Additional Python and Streamlit experiments are available in the repository root.

## Getting Started

### Prerequisites

- Python 3.12
- Git
- Ollama (for local LLM applications)

### Clone the repository

```bash
git clone https://github.com/RaghavendraReddyM134/GENAI-LLM-PROJECTS.git
cd GENAI-LLM-PROJECTS
```

### Set up a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the dependencies listed in the relevant project folder's `requirements.txt`.

### Set up Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.1
```

Start the model:

```bash
ollama run llama3.1
```

Follow the individual project README files for application-specific instructions.

## Learning Objectives

- Understand how Large Language Models work in practical applications.
- Integrate local LLMs using Ollama.
- Explore LangChain prompts, chains, and text processing.
- Understand document chunking and retrieval-based question answering.
- Build AI agents and tasks using CrewAI.
- Develop interactive AI applications using Streamlit.
- Explore the foundations of Retrieval-Augmented Generation (RAG).

## Future Enhancements

- Vector database integration using Chroma or FAISS.
- PDF-based question-answering applications.
- Multi-agent systems using CrewAI.
- Conversational memory and chat history.
- RAG evaluation and retrieval optimization.
- Docker-based deployment and AWS hosting.

## Author

**Raghavendra Reddy M**

GitHub: [RaghavendraReddyM134](https://github.com/RaghavendraReddyM134)

---

*This repository is continuously evolving as I explore and build practical Generative AI and LLM applications.*
