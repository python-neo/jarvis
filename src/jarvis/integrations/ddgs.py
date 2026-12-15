from langchain.mcp import MCPAdapter

ddgs_config = {
    "mcpServers" : {
        "ddgs" : {
            "command" : "cmd",
            "args" : [
                "/c",
                "ddgs",
                "mcp"
            ]
        }
    }
}


async def get_ddgs_tools () :
    async with MCPAdapter ( ddgs_config ) as adapter :
        return await adapter.list_tools ()