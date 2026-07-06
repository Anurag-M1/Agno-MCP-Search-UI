[![MseeP.ai Security Assessment Badge](https://mseep.net/pr/anurag-m1-agno-mcp-search-ui-badge.png)](https://mseep.ai/app/anurag-m1-agno-mcp-search-ui)

# Agno MCP Search UI

A Python project that connects an Agno agent to MCP servers and lets you query them from:

- A web UI (`Streamlit`)
- Two CLI scripts (`Airbnb` and `Firecrawl`)
- live : https://agno-mcp-search-ui.onrender.com

<img width="828" height="599" alt="Agno MCP" src="https://github.com/user-attachments/assets/cc0140be-498c-4210-9271-cc7ea71fcedf" />

## Features

- One UI to run MCP queries
- Source switcher:
  - `Firecrawl` for web search/crawl queries
  - `Airbnb` for stay/listing queries
- Shared backend service (`mcp_agent.py`) used by UI and CLI

## Tech Stack

- Python
- [Agno](https://github.com/agno-agi/agno)
- Groq model API (`qwen/qwen3-32b`)
- MCP servers via `npx`
  - `@openbnb/mcp-server-airbnb`
  - `firecrawl-mcp`
- Streamlit

## Prerequisites

- Python 3.10+
- Node.js + npm (`npx` required)
- API keys:
  - `GROQ_API_KEY`
  - `FIRECRAWL_API_KEY` (required for Firecrawl flow)

## Setup

```bash
cd "Agno MCP"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in project root:

```env
GROQ_API_KEY=your_groq_api_key
FIRECRAWL_API_KEY=your_firecrawl_api_key
```

## Run Web UI

```bash
python3 -m streamlit run app.py
```

## Run CLI

Airbnb MCP:

```bash
python3 agno_ai_agent_mcp_tools1.py
```

Firecrawl MCP:

```bash
python3 agno_ai_agent_mcp_tools2.py
```

## Project Structure

```text
app.py                          # Streamlit UI
mcp_agent.py                    # Shared MCP agent service
agno_ai_agent_mcp_tools1.py     # Airbnb CLI script
agno_ai_agent_mcp_tools2.py     # Firecrawl CLI script
requirements.txt
README.md
```

## Credits

Developed and Designed By Anurag Singh  
GitHub: [github.com/anurag-m1](https://github.com/anurag-m1)  
Instagram: [instagram.com/ca_anuragsingh](https://instagram.com/ca_anuragsingh)
