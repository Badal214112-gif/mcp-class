# Task 1
# import asyncio
# from fastmcp import Client

# client = Client("Server_practice.py")


# async def main():
#     async with client:                                   # ek baar connect, teeno kaam andar

#         # ===== TOOLS =====
#         tools = await client.list_tools()
#         for t in tools:
#             print("Tool:", t.name)

#         result = await client.call_tool("add", {"a": 10, "b": 5})
#         print("add:", result.data)

#         # ===== RESOURCES =====
#         resources = await client.list_resources()
#         for r in resources:
#             print("Resource:", r.uri)

#         data = await client.read_resource("info://about")
#         print("About:", data[0].text)

#         # ===== PROMPTS =====
#         prompts = await client.list_prompts()
#         for p in prompts:
#             print("Prompt:", p.name)

#         msg = await client.get_prompt("regulation", {"input": "50"})
#         print("Prompt text:", msg.messages[0].content.text)


# asyncio.run(main())







# Task 2

import asyncio
from fastmcp import Client
from fastmcp.exceptions import ToolError

client = Client("async_practice.py")


async def main():
    async with client:
        for name in ["Badal214112-gif", "fake-user-xyz-999"]:     # ek sahi, ek fake
            try:
                result = await client.call_tool("github_user", {"username": name})
                print("✅", result.data)
            except ToolError as e:
                print("❌", e)


asyncio.run(main())