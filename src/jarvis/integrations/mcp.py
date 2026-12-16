import os
from pathlib import Path

from dotenv import load_dotenv
from fastmcp import ClientGroup
from langchain.mcp import MCPAdapter

PROJECT_ROOT = Path (__file__).resolve ().parents [3]


def _get_mcp_config () -> dict :
    """Build the configured MCP server map without requiring optional keys."""

    load_dotenv (PROJECT_ROOT / ".env")

    servers = {
        "ddgs" : {
            "command" : "cmd",
            "args" : ["/c", "ddgs", "mcp"]
        },
        "weather" : {
            "command" : "cmd",
            "args" : [
                "/c",
                "npx",
                "-y",
                "@dangahagan/weather-mcp@latest"
            ],
            "env" : {
                "WEATHER_UNITS" : "metric",
                "ENABLED_TOOLS" : "basic"
            }
        }
    }

    context7_api_key = os.environ.get ("CONTEXT7_API_KEY")

    if context7_api_key :
        servers ["context7"] = {
            "command" : "cmd",
            "args" : [
                "/c",
                "npx",
                "-y",
                "@upstash/context7-mcp@latest"
            ],
            "env" : {
                "CONTEXT7_API_KEY" : context7_api_key
            }
        }

    github_token = os.environ.get ("GITHUB_PERSONAL_ACCESS_TOKEN")

    if github_token :
        servers ["github"] = {
            "command" : "cmd",
            "args" : [
                "/c",
                "npx",
                "-y",
                "@modelcontextprotocol/server-github"
            ],
            "env" : {
                "GITHUB_PERSONAL_ACCESS_TOKEN" : github_token
            }
        }

    memory_file = PROJECT_ROOT / ".jarvis" / "memory.jsonl"
    memory_file.parent.mkdir (parents = True, exist_ok = True)
    servers ["memory"] = {
        "command" : "cmd",
        "args" : [
            "/c",
            "npx",
            "-y",
            "@modelcontextprotocol/server-memory"
        ],
        "env" : {
            "MEMORY_FILE_PATH" : str (memory_file)
        }
    }

    return {"mcpServers" : servers}


async def get_mcp_tools () -> list :
    """Load the configured DDGS, Weather, GitHub, Context7, and Memory tools."""

    client_group = ClientGroup.from_config (_get_mcp_config ())

    async with MCPAdapter (client_group) as adapter :
        return await adapter.list_tools ()
