# CrewAI Projects

This folder contains practical experiments with CrewAI, AI agents, task definitions, and local Large Language Models.

## Project: Local LLM with CrewAI

**File:** `LocalLLMwithCrewAI.py`

### Overview

This project demonstrates how to build an interactive AI application using Streamlit and CrewAI, powered by a locally hosted Ollama model.

Users enter a prompt through the Streamlit interface. A CrewAI agent processes the assigned task using the local LLM and returns a generated response.

### Technologies Used

- Python
- CrewAI
- Ollama
- Llama 3.1
- Streamlit

### Architecture

1. User enters a prompt in Streamlit.
2. CrewAI initializes an AI agent.
3. A task is assigned to the agent.
4. The agent uses the configured Ollama LLM.
5. CrewAI executes the task.
6. The generated response is displayed in Streamlit.

### Understanding CrewAI Components

| Component | Purpose |
|---|---|
| Agent | Defines the role, goal, and backstory |
| Task | Defines the work the agent must perform |
| Crew | Coordinates agents and tasks |
| LLM | Provides the language model used by the agent |

### Installation

Create a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Ollama Setup

Download the Llama 3.1 model:

```bash
ollama pull llama3.1
```

Make sure the Ollama service is running.

### Run the Application

```bash
streamlit run LocalLLMwithCrewAI.py
```

Open the Streamlit URL displayed in your terminal, usually:

`http://localhost:8501`

### Learning Outcomes

- Understanding AI agent architecture.
- Creating agents using CrewAI.
- Defining tasks and expected outputs.
- Configuring a local LLM with Ollama.
- Integrating CrewAI into a Streamlit application.
- Understanding sequential task execution.

### Future Enhancements

- Build a multi-agent architecture.
- Introduce Researcher, Analyst, and Writer agents.
- Implement agent collaboration.
- Add task delegation and structured outputs.
- Integrate external tools and APIs.
- Deploy the application using Docker and AWS.

---

Part of my hands-on exploration of AI agents and Generative AI.
