# 🏗️ Architecture Overview

## Flow

User → Flask API → Agent → RAG → LLM → Response

## Components

- Frontend:
  HTML, Tailwind CSS (Chat UI)

- Backend:
  Flask (app.py)

- AI Layer:
  - Agents (src/agents)
  - RAG (src/rag)
  - Tools (src/tools)

- MCP:
  Context management system

## Features

- Chat-based interaction
- Code debugging
- File upload & analysis

## Observability

- Console logging
- Error handling in API