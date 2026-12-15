import os

from langchain.mcp import MCPAdapter


def _create_context7_client (api_key : str) -> MCPAdapter :
    return MCPAdapter (
        {
            "mcpServers" : {
                "context7" : {
                    "command" : "cmd",
                    "args" : [
                        "/c",
                        "npx",
                        "-y",
                        "@upstash/context7-mcp@latest"
                    ],
                    "env" : {
                        "CONTEXT7_API_KEY" : api_key
                    }
                }
            }
        }
    )


async def get_context7_tools () :
    api_key = os.environ.get ("CONTEXT7_API_KEY")

    if not api_key :
        return []

    context7_client = _create_context7_client (api_key)

    async with context7_client as adapter :
        return await adapter.list_tools ()
