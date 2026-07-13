from fastmcp import FastMCP

mcp = FastMCP("demo server")

@mcp.tool()
def add(a:int , b: int)->int:
    '''take two integers as arguments and return their sum'''
    return a+b

if __name__=="__main__":
    mcp.run(transport="http",host="127.0.0.1",port=8000)