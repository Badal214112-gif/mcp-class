from fastmcp import FastMCP

server=FastMCP("Mathmatical tool",
               instructions="Use this server for arithmatic operations like add, subtract, multiply and divide")


@server.resource("info://about")
def about()->str:
    """There are only 2 tools in the server, add and sub"""
    return "This is a simple math server"


@server.resource("info://{Name}")
def user(Name:str)->str:
    """Get info about user"""
    return f"Hello {Name}, welcome to the server."


@server.prompt
def regulation(input:int)->str:
    """It helps to understand the difference of other tool outputs"""
    return f"your input is {input}, please use this to compare the difference between this and output of tools"

@server.tool
def add(a:float,b:float)->float:
    """Add two numbers"""
    return a+b

@server.tool
def sub(a:float,b:float)->float:
    """Subtract two numbers"""
    return abs(a-b)


if __name__=="__main__":
    server.run()
