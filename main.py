from fastmcp import FastMCP
import random
import json

# Create the FastMCP server instance
mcp = FastMCP(" Simple Calculator Server ")

# Tool : Add two numbers
@mcp.tool()
def add(a: int, b: int) -> int:
    """ Add two numbers together
    
    Args:
        a: The first number
        b: The second number

    Returns:
        The sum of the two numbers
    """
    return a + b

# Tool : Generate a random number
@mcp.tool()
def generate_random_number(min: int =1 , max: int =100) -> int:
    """ Generate a random number between a minimum and maximum value
    
    Args:
        min: The minimum value
        max: The maximum value

    Returns:
        The random number
    """
    return random.randint(min, max)

# Resource : Server Information
@mcp.resource("info://server")
def server_info() ->str: 
    """Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version" : "1.0.0",
        "description" : "A basic MCP Server with math tools.",
        "tools":["add", "random_number"],
        "author": "John Doe"
    }
    return json.dumps(info, indent=2)

# Start the server
if __name__ == "__main__":
    mcp.run(transport = "http", host = "0.0.0.0", port = 8000) # default transport is stdio
    