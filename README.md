# BKHK MCP Client — Podcast AI Assistant

A Python MCP client that connects an AI agent to a podcast knowledge base, allowing it to answer parenting questions as if it were the podcaster — grounded exclusively in podcast content.

This is **Part 2** of the *"How to build your podcast AI assistant"* series. Part 1 covers building the MCP server and the ChromaDB podcast database.

---

## Architecture

```
User question
      │
      ▼
 AI Agent (LLM)
 ┌─────────────────────────────────┐
 │  System prompt defines:         │
 │  • Persona & tone               │
 │  • Knowledge scope              │
 │  • Guardrails & redirections    │
 │  • Answer format                │
 └────────────────┬────────────────┘
                  │ MCP tool call
                  ▼
         MCP Server (RAG)
         query_podcast_advices
                  │
                  ▼
        ChromaDB Podcast Database
```

The agent and the database are fully decoupled via the [MCP protocol](https://modelcontextprotocol.io/):
- **Swap the LLM** (Mistral → Claude → Gemini) without touching the server.
- **Update the database** without changing the agent code.
- **Reconfigure the persona** by editing the system prompt — no code change required.

---

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A running instance of the BKHK MCP server (see Part 1)
- A [Mistral API key](https://console.mistral.ai/)

---

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd BKHK-mcp-client
```

### 2. Install dependencies

```bash
uv sync
```

Or with pip:

```bash
pip install -e .
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your values:

| Variable | Description |
|---|---|
| `MISTRAL_API_KEY` | Your Mistral API key |
| `MCP_SERVER_URL` | URL of the running MCP server |
| `AGENT_NAME` | Display name of the agent |
| `AGENT_DESCRIPTION` | Short description of the agent's role |
| `AGENT_SYSTEM_PROMPT` | Full system prompt (persona, guardrails, answer format) |

> **Never commit `.env` to version control.** It is already listed in `.gitignore`.

### 4. Start the MCP server

Make sure the BKHK MCP server is running and reachable at the URL defined in `MCP_SERVER_URL`. Refer to the [BKHK MCP Server repository](#) for setup instructions.

---

## Usage

```bash
uv run python src/podcast_mcp_client.py
```

The agent will start an interactive session in your terminal:

```
Connecting to BkHK MCP Server...
Available tools: ['query_podcast_advices']

Hi I am your BKHK Podcast Teacher Agent. Ask me anything about early childhood and parenting!
(Type 'exit', 'quit' or 'bye' to end the session)

 Your request: _
```

Type your parenting question and the agent will:
1. Query the podcast database via the MCP tool
2. Answer in the podcaster's voice, citing the relevant episodes with their Spotify URLs
3. Offer a coaching session referral when appropriate

---

## System Prompt Design

The system prompt follows a four-part structure that controls every aspect of the agent's behaviour:

| Section | Purpose |
|---|---|
| **Who is the agent?** | Defines persona, tone, register, and communication style |
| **What does it know?** | Prevents hallucination — answers must come from the podcast database |
| **When does it stop?** | Defines refusals: medical advice, danger situations → redirect only |
| **How does it answer?** | Controls answer shape: validate emotion first, advise, keep it short, offer to go deeper |

---

## Key Design Decisions

**LLM-agnostic** — The MCP architecture decouples the agent from the model. Switching from Mistral to Claude or Gemini requires only a one-line change in the client.

**RAG via MCP** — The agent has no embedded knowledge. Every answer is grounded in the ChromaDB vector database queried at runtime through the MCP tool, which eliminates hallucination on out-of-scope topics.

**Configuration over code** — All agent behaviour (persona, guardrails, answer format) lives in environment variables, not in source code. A new client deployment requires only a new `.env` — no code changes.

---

## Project Structure

```
BKHK-mcp-client/
├── src/
│   └── podcast_mcp_client.py   # Agent + MCP client logic
├── main.py                   # Entry point stub
├── pyproject.toml            # Dependencies
├── .env.example              # Environment variable template
├── .env                      # Local config (gitignored)
└── .gitignore
```

---

## Related Repositories

- **BKHK MCP Server** — the MCP server exposing the `query_podcast_advices` tool and the ChromaDB podcast database (Part 1)

---

## Author

**Nathan Barranco-Janniaux**
