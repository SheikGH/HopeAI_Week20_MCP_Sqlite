# HopeAI Week 20 — MCP SQLite + LangChain + Gemini

Course workspace for Week 20 of HopeAI. This folder is the Git repository root for [HopeAI_Week20_MCP_Sqlite](https://github.com/SheikGH/HopeAI_Week20_MCP_Sqlite).

The main application is a command-line SQLite assistant. It uses **Model Context Protocol (MCP)** to talk to a SQLite MCP server, **LangChain** to run an agent, and **Google Gemini** to answer natural-language questions about the database.

## Project index

| Path | Role |
| --- | --- |
| [README.md](README.md) | Master README for this week folder (this file) |
| [.gitignore](.gitignore) | Blocks secrets, virtual environments, caches, and other local files from Git |
| [Mcp_sqlite.txt](Mcp_sqlite.txt) | Original setup notes from the lab |
| [Mcp_sqlite_compatible.txt](Mcp_sqlite_compatible.txt) | Compatible package versions and install notes |
| [sqlite_mcp_langchain_gemini/](sqlite_mcp_langchain_gemini/) | Runnable Python project |
| [sqlite_mcp_langchain_gemini/README.md](sqlite_mcp_langchain_gemini/README.md) | Full project README: setup, run steps, schema, and notes |
| [sqlite_mcp_langchain_gemini/sqlite_mcp.py](sqlite_mcp_langchain_gemini/sqlite_mcp.py) | CLI assistant: loads Gemini, starts the MCP SQLite server, and answers queries |
| [sqlite_mcp_langchain_gemini/database.db](sqlite_mcp_langchain_gemini/database.db) | Sample SQLite database (`users`, `inventory`, `vendors`) |
| [sqlite_mcp_langchain_gemini/.env.example](sqlite_mcp_langchain_gemini/.env.example) | Template for `GOOGLE_API_KEY` (safe to commit) |
| [sqlite_mcp_langchain_gemini/pyproject.toml](sqlite_mcp_langchain_gemini/pyproject.toml) | Project metadata and pinned dependencies |
| [sqlite_mcp_langchain_gemini/uv.lock](sqlite_mcp_langchain_gemini/uv.lock) | Locked dependency versions |

## What this project does

1. Loads `GOOGLE_API_KEY` from a local `.env` file.
2. Starts the archived MCP SQLite server over stdio.
3. Loads MCP tools into a LangChain agent.
4. Sends each user question to Gemini (`gemini-3.8-flash`).
5. Lets the agent inspect and query `database.db`, then prints the answer.

Type `exit` at the prompt to stop.

## Quick start

Full setup lives in the [project README](sqlite_mcp_langchain_gemini/README.md). Short version on Windows:

```powershell
cd sqlite_mcp_langchain_gemini
python -m uv sync
copy .env.example .env
# Edit .env and set GOOGLE_API_KEY to a real Gemini key
.\.venv\Scripts\python.exe sqlite_mcp.py
```

Before the first run, confirm that `sqlite_mcp.py` points at:

- your local `.env` file
- the cloned MCP SQLite server folder (`servers-archived/src/sqlite`)
- `database.db`

Those paths are currently machine-specific.

## Security

- Keep the real Gemini key in `sqlite_mcp_langchain_gemini/.env` only.
- Commit `.env.example`, never `.env`.
- `.gitignore` excludes `.env`, `.venv/`, `sqlite_mcp_langchain_gemini/docs/`, caches, and other local files.

## Author

Sheik Abdul Khadar
