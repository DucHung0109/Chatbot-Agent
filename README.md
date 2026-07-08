A conversational AI coworker prototype built with Python and LangGraph-style workflows. It simulates a persona-driven assistant that can chat with a user, maintain memory, generate hints, and persist context for later use.

![Flow](Flow.drawio.png)

## Overview

The project combines:

- A conversational agent powered by an LLM
- Persona-based prompting using YAML configuration
- Memory persistence and session-based state management
- A graph workflow for routing between memory updates, hint generation, and persistence

This makes it suitable for experimenting with AI assistants that behave like teammates or project-support agents. At the current stage, it supports a single user and a single conversation through the CLI.

## Project Structure

- app/main.py — entry point for the interactive CLI
- app/workers.py — background worker that processes memory update events
- app/agents/ — agent and supervisor implementations
- app/graph/ — main graph definitions for the chat workflow
- app/nodes/ — reusable workflow nodes
- app/offline_graph/ — offline processing pipeline
- app/memory/ — memory models, services, and repositories
- app/config/personas/ — persona definitions
- data/ — session memory data stored on disk

## Features

- Persona-driven chat behavior
- Session-aware memory handling
- Event-driven offline processing
- YAML-based persona configuration
- Persistent memory snapshots for future interactions
- Delete too old turn

## Requirements

```bash
pip install -r requirements.txt
```

## Configuration

Create or update the environment file at the project root:

```env
GROQ_API=your_groq_api_key
GEMINI_API=your_gemini_api_key
memory=E:/Edtronaut/data/
UPDATE_INTERVAL=5
```

If you are using a different model provider, adjust the client configuration in app/llm/client.py accordingly.

## Running the Application

From the project root, run:

```bash
python app/main.py
```

You will be prompted to enter a message in the terminal. The assistant will respond based on the configured persona and memory state.

## How It Works

1. The CLI starts the application and initializes the agent.
2. User messages are passed into the graph workflow.
3. The workflow loads relevant memory and hints.
4. The agent generates a response using persona instructions.
5. Memory updates are published to the event bus and persisted for later use.

## Customizing Personas

Persona definitions are stored in YAML files under app/config/personas/. You can create your own persona by editing an existing file or adding a new one.

Example persona fields include:

- name
- role
- personality
- goals
- constraints
- communication_style

## Futurework

I have some plan for futurework:
- supervisor in online pharse will use LLM to evalute the conversation -> stuck? need RAG? need call tool?
- use vector database for knowledge in project(to retrivel).
- I have router in offline pharse to generate hint but it's disable now because the supervisor can't evalute the conversation.
- Use professional database to store.

## License

This project is intended for experimentation and educational purposes.
