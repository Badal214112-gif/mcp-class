import asyncio
from fastmcp import Client
from practice import mcp

async def main():
    async with Client(mcp) as client:
        tools = await client.list_tools()
        print("Tools:", [t.name for t in tools])

        result = await client.call_tool("add_num", {"a": 2, "b": 3})
        print("add:", result.content[0].text)

        result = await client.call_tool("greet", {"name": "Badal"})
        print("greet:", result.content[0].text)

asyncio.run(main())