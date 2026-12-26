import asyncio
import os
import shutil
import sys
from pathlib import Path
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")
print("Environment variables loaded from .env file")

# Cursor/PowerShell sessions may not include Python Scripts, so resolve uv.exe if needed.
if not shutil.which("uv"):
    uv_scripts = Path(sys.base_prefix) / "Scripts"
    if (uv_scripts / "uv.exe").exists():
        os.environ["PATH"] = str(uv_scripts) + os.pathsep + os.environ.get("PATH", "")

mcp_sqlite_dir = os.environ.get("MCP_SQLITE_DIR", "").strip()
if not mcp_sqlite_dir:
    raise SystemExit(
        "MCP_SQLITE_DIR is not set. Add it to .env, for example: "
        "MCP_SQLITE_DIR=path/to/servers-archived/src/sqlite"
    )

mcp_sqlite_path = Path(mcp_sqlite_dir)
if not mcp_sqlite_path.exists():
    raise SystemExit(f"MCP SQLite server folder not found: {mcp_sqlite_path}")

db_path = PROJECT_ROOT / "database.db"
if not db_path.exists():
    raise SystemExit(f"Database file not found: {db_path}")

# Initialize model and server parameters
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    api_key=os.environ["GOOGLE_API_KEY"],
    thinking_level="low",
    max_retries=6,
)
server_params = StdioServerParameters(
    command="uv",
    args=[
        "--directory",
        str(mcp_sqlite_path),
        "run",
        "mcp-server-sqlite",
        "--db-path",
        str(db_path),
    ],
)


async def process_query(agent, query):
    response = await agent.ainvoke({"messages": [{"role": "user", "content": query}]})
    last_message = response["messages"][-1]
    content = last_message.content
    if isinstance(content, list):
        return "".join(
            part.get("text", str(part)) if isinstance(part, dict) else str(part)
            for part in content
        )
    return content


async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_agent(model, tools)

            print("SQLite Database Assistant (type 'exit' to quit)")

            while True:
                query = input("\nEnter your query: ").strip()
                if query.lower() == "exit":
                    break
                if not query:
                    print("Please enter a valid query.")
                    continue

                print("\nProcessing...\n")
                try:
                    response = await process_query(agent, query)
                    print(f"\nAnswer: {response}")
                except Exception as e:
                    print(f"\nError: {e}")
                    print("Please try again.")


if __name__ == "__main__":
    asyncio.run(main())
