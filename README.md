# LangChain notes

Hands-on notebooks for LangChain: chat models, messages, chains, and ReAct agents.

Work through **part1 → part2 → part3** in order. Each part builds on the last.

## Models

Notebooks use these OpenAI models (cheap options for toy examples):

- `gpt-5.6-luna`
- `gpt-4.1-nano`
- `gpt-5-mini`

## Setup

```bash
uv sync
cp .env.example .env   # then set OPENAI_API_KEY
```

Open notebooks with the project `.venv` kernel.

## Run order

1. **part1** — basics, messages, structured output
2. **part2** — chains, custom runnables, parallel chains, conditional routing
3. **part3** — ReAct agents (web tools, then a SQL agent on SQLite)

Before opening part3, seed the sales database:

```bash
cd part3
uv run init_db.py
```

That creates `part3/SalesDB/sales.db`. Optional check: `uv run demo_db.py`.
