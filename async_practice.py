# # Task 1
# # from fastmcp import FastMCP
# # import asyncio

# # server=FastMCP("Practice")

# # @server.tool
# # async def add_num(a:int,b:int)->int:
# #     """Add two numbers"""
# #     await asyncio.sleep(5)
# #     return a+b

# # if __name__=="__main__":
# #     server.run()




# # Task 2

# from fastmcp import FastMCP
# import httpx

# server=FastMCP("Practice")

# @server.tool
# async def github_user(username:str)->str:
#     """Get info of github user"""
#     url=f"https://api.github.com/users/{username}"

#     async with httpx.AsyncClient() as client:
#         response=await client.get(url)

#     data=response.json()
#     return f"{data['name']} | Repos: {data['public_repos']} | Followers: {data['followers']}"

# if __name__=="__main__":
#     server.run()






# Task 3

import httpx
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError                 # NAYA

server = FastMCP("GitHub Info")

@server.tool
async def github_user(username: str) -> str:
    """Get public info of a GitHub user."""
    url = f"https://api.github.com/users/{username}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code == 404:                     # NAYA: GitHub ne "nahi mila" bola?
        raise ToolError(f"User '{username}' GitHub par nahi mila. Spelling check karo.")

    data = response.json()                               # yahan tak aaye = user mil gaya ✅
    return f"{data['name']} | Repos: {data['public_repos']} | Followers: {data['followers']}"


if __name__ == "__main__":
    server.run()


