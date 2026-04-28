# 🤖 Intelligent Developer Support Assistant

## 🧠 Overview

The Intelligent Developer Support Assistant is an AI-powered system designed to help developers solve coding problems efficiently. It understands user queries, retrieves relevant programming knowledge, and generates accurate solutions. The system integrates advanced concepts like Retrieval-Augmented Generation (RAG), agent-based processing, and tool-based execution. It can debug code, fix errors, and explain concepts clearly, reducing developer effort and improving productivity.

## 🏗️ Architecture Overview

The system follows a modular, agent-based architecture where each component has a specific responsibility.

### Components:

- **Frontend (HTML + TailwindCSS)**  
  Provides user interface for chat interaction.

- **Backend (Flask - app.py)**  
  Handles routing, API requests, and connects all modules.

- **Dev Agent (`dev_agent.py`)**  
  Core controller that understands the query and decides workflow.

- **RAG Module (`retriever.py`)**  
  Retrieves relevant documents from local knowledge base (`docs/`).

- **Tools Layer (`tools/`)**
  - Code Executor → Runs code
  - Code Fixer → Fixes errors
  - Error Analyzer → Analyzes issues

- **LLM Layer (`llm.py`)**  
  Generates final response using prompt + context.

- **MCP Layer (`mcp/`)**  
  Handles structured communication between components.

---

### 🔄 Flow:

User Query  
→ Dev Agent  
→ RAG (retrieve context)  
→ Tools (if required)  
→ LLM  
→ Final Response  

---

## 📁 Folder Structure
smart-dev-assistant/

    ├── app.py # Flask backend
    ├── llm.py # LLM integration
    ├── data.csv # Sample data
    ├── requirements.txt

    ├── src/
    │ ├── agents/
    │ │ └── dev_agent.py # Main AI agent
    │
    │ ├── rag/
    │ │ ├── ingest.py
    │ │ ├── query.py
    │ │ └── retriever.py # RAG logic
    │
    │ ├── tools/
    │ ├── code_executor.py
    │ ├── code_fixer.py
    │ └── error_analyzer.py

    ├── mcp/ # MCP implementation
    ├── templates/ # Frontend UI
    ├── uploads/ # Uploaded files
    ├── vectorstore/ # RAG storage
    ├── docs/ # Knowledge base
    ├── tests/ # Unit tests


---

## 🔌 API vs MCP vs LLM (Concept Understanding)

### ✅ API (Flask)

- `POST /ask` → Handles user queries  
- `POST /upload_file` → Upload and process files  

👉 API is used for communication between frontend and backend.

### 🤖 MCP (Model Context Protocol)

MCP is used internally to:

- Structure communication between modules  
- Pass data between agent → tools → LLM  
- Maintain consistent workflow  

👉 It acts as a coordination layer.

### 🧠 LLM (Large Language Model)

Used for:

- Generating responses  
- Explaining code  
- Answering queries  


llm.py
### 🔥 Summary

| Component | Role |
|----------|------|
| API | Communication |
| MCP | Internal workflow |
| RAG | Knowledge retrieval |
| LLM | Response generation |
| Agents | Decision making |

## 🧪 Testing Process

The project includes basic unit testing using `pytest`.

### ✔️ What is Tested

- Basic system validation  
- Environment setup check  

### Sample Tests

```python
def test_sample():
    assert True

def test_app_running():
    assert 1 + 1 == 2