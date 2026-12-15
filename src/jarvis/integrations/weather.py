from langchain.mcp import MCPAdapter

weather_config = {
    "mcpServers" : {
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
}


async def get_weather_tools () :
    async with MCPAdapter ( weather_config ) as adapter :
        return await adapter.list_tools ()