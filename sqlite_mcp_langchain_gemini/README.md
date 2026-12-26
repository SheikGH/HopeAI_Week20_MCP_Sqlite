# SQLite MCP LangChain Gemini

Command-line database assistant for HopeAI Week 20. Ask questions in plain English. The app uses a LangChain agent with Google Gemini and MCP tools from a SQLite MCP server.

Week overview and file index: [../README.md](../README.md)

## Architecture

```text
You (CLI)
  -> sqlite_mcp.py
      -> Gemini 3.8 Flash (langchain-google-genai)
      -> LangChain agent + MCP tools
      -> MCP SQLite server (stdio, uv run mcp-server-sqlite)
      -> database.db
```

- **MCP client**: starts the SQLite MCP server and loads its tools.
- **LangChain agent**: chooses tools such as list tables, describe schema, and run SQL.
- **Gemini**: interprets the question and writes the final answer.
- **SQLite**: sample data in `database.db`.

## Sample database

`database.db` contains three tables:

| Table | Columns | Rows |
| --- | --- | --- |
| `users` | `id`, `name` | 3 |
| `inventory` | `item_id`, `item_name`, `quantity`, `price`, `category` | 10 |
| `vendors` | `VendorID`, `VendorName`, `ContactEmail`, `PhoneNumber`, `Address` | 10 |

Example questions:

```text
List all tables and show the users
How many items are in inventory?
Show vendors and their contact emails
What is the most expensive item?
```

## Prerequisites

- Windows PowerShell (these notes use Windows paths)
- Python 3.15 (`requires-python = ">=3.15"`, recorded in `.python-version`)
- [uv](https://docs.astral.sh/uv/) (`python -m pip install uv`)
- A Google Gemini API key
- Git, to clone the archived MCP SQLite server

Pinned packages in `pyproject.toml`:

| Package | Version |
| --- | --- |
| `mcp` | `1.30.0` |
| `langchain` | `1.0.5` |
| `langchain-mcp-adapters` | `0.1.12` |
| `langgraph` | `1.0.2` |
| `langgraph-prebuilt` | `1.0.2` |
| `langchain-google-genai` | `4.6.1` |

Compatibility notes:

- Keep `mcp` on 1.x. `mcp==1.21.0` fails with pydantic 2.14+, and `mcp` 2.x breaks `langchain-mcp-adapters==0.1.12`.
- Pin `langgraph-prebuilt==1.0.2` with `langgraph==1.0.2`. A newer `langgraph-prebuilt` causes `ImportError`.
- Use `langchain-google-genai==4.6.1` with `gemini-3.8-flash` so Gemini tool calls keep thought signatures.
- `sqlite_mcp.py` imports `python-dotenv` to load `.env`. If the import fails after `uv sync`, install it with `python -m uv add python-dotenv`.

## Setup

### 1. Open this project folder

```powershell
cd E:\Study\Study2026\AI\HopeAI\Workspace\Week20_MCP\1.mcp-sqlite-langchain-gemini\sqlite_mcp_langchain_gemini
```

If you cloned from GitHub, use the clone path instead.

### 2. Create the virtual environment

```powershell
python -m uv sync
```

This reads `pyproject.toml` and `uv.lock` and creates `.venv`.

### 3. Add the Gemini API key

Copy the example file and edit `.env`:

```powershell
copy .env.example .env
```

`.env` should contain only your real key:

```text
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

Never commit `.env`. Git ignores it.

### 4. Clone the MCP SQLite server

The assistant starts the archived SQLite MCP server:

```powershell
git clone https://github.com/modelcontextprotocol/servers-archived
```

The current `sqlite_mcp.py` expects that server at:

```text
D:/Servers/MCP/servers-archived/src/sqlite
```

If your clone lives somewhere else, that directory path in `sqlite_mcp.py` must match your machine before you run the app.

### 5. Confirm local paths in `sqlite_mcp.py`

This local copy currently uses absolute paths for:

- `.env`
- the MCP server directory
- `database.db`

After a clone, those paths need to match the new machine.

## Run

From this project folder:

```powershell
.\.venv\Scripts\python.exe sqlite_mcp.py
```

Expected startup:

```text
Environment variables loaded from .env file
SQLite Database Assistant (type 'exit' to quit)

Enter your query:
```

Type a question, press Enter, then type `exit` to quit.

## Project files

```text
sqlite_mcp_langchain_gemini/
  README.md              Project documentation (this file)
  sqlite_mcp.py          CLI assistant
  main.py                uv package entry stub
  database.db            Sample SQLite database
  pyproject.toml         Dependencies and project metadata
  uv.lock                Locked dependency versions
  .python-version        Python 3.15
  .env.example           API key template (commit this)
  .env                   Real API key (do not commit)
  src/
    sqlite_mcp_langchain_gemini/
      __init__.py        Package stub from uv init
```

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `KeyError: 'GOOGLE_API_KEY'` | `.env` exists and contains `GOOGLE_API_KEY=...` with no extra quotes required |
| `No module named dotenv` | Install `python-dotenv` in the project venv |
| `uv` is not found | Install uv, or keep Python `Scripts` on `PATH` |
| MCP server fails to start | Clone `servers-archived` and confirm the `--directory` path in `sqlite_mcp.py` |
| Database not found | Confirm the `--db-path` value points at `database.db` |
| Import errors after install | Recreate the venv with `python -m uv sync` and keep the pinned versions above |

## Security

- Store the Gemini key only in `.env`.
- Commit `.env.example`, never `.env`.
- Do not paste API keys into README files, chat logs, or Git commits.
