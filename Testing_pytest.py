import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError        # error ka test karne ke liye
from async_practice import server               # Meri server file


@pytest.mark.asyncio
async def test_real_user():                     # Test 1: Real user
    async with Client(server) as client:
        result=await client.call_tool("github_user",{"username":"Badal214112-gif"})
        assert "Repos" in result.data           # jawab mein "Repos" hona chahiye


@pytest.mark.asyncio
async def test_fake_user():                     # Test 2: Fake user
    async with Client(server) as client:
        with pytest.raises(ToolError):          # yahan ToolError AANA chahiye
            await client.call_tool("github_user", {"username": "fake-user-xyz-99999"})