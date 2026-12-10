# from fastmcp import FastMCP

# mcp=FastMCP("Practice")


# @mcp.tool
# def greet(name:str)->str:
#     """Say hello to a person"""
#     return f"Hello, {name}"

# @mcp.tool
# def add_num(a:int,b:int)->int:
#     """Add two numbers"""
#     return a+b


# if __name__=="__main__":
#     mcp.run()



from fastmcp import FastMCP

mcp=FastMCP("Practice")

@mcp.resource("info://about")
def about()->str:
    """Basic info about this server"""
    return "Yeh Badal MCP server hai"



@mcp.tool
def multiply(a:int,b:int)->int:
    """Multiply 2 numbers"""
    return a*b

if __name__=="__main__":
    mcp.run()





# # for testing
# # uv run fastmcp dev inspector practice.py



# # for connecting to claude
# # uv run fastmcp install claude-desktop main.py