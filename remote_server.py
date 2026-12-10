from fastmcp import FastMCP

server=FastMCP("practice",
               instructions="I am practicing remote server here")

@server.tool
def add(a:int,b:int)->int:
    """Add two numbers"""
    return a+b

if __name__=="__main__":
    server.run(
        transport="http",
        host="127.0.0.1",
        port=8000   
    )