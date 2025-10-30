"""Math computation server using MCP's fastmcp.

This module exposes simple arithmetic operations (add, multiply)
as MCP tools. It is intentionally small — each tool accepts two
numeric values and returns the numeric result.

Run this file directly to start the MCP server using stdio transport.
"""

from mcp.server.fastmcp import fastmcp

# Create the MCP server instance. Name, description and default port
# are provided to fastmcp so the server can register itself.
mcp = fastmcp("mathserver", "A math computation server", 8000)


@mcp.tool()
def add(a: float, b: float) -> float:
    """Return the sum of two numbers.

    Args:
        a: First addend (int or float).
        b: Second addend (int or float).

    Returns:
        The numeric sum a + b as a float (or int when inputs are ints).

    Notes:
        This function intentionally performs no heavy validation — it
        relies on duck typing. If non-numeric types are passed, Python
        will raise the appropriate exception (TypeError).
    """
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Return the product of two numbers.

    Args:
        a: Multiplicand (int or float).
        b: Multiplier (int or float).

    Returns:
        The numeric product a * b.

    Notes:
        Like `add`, this function uses duck typing and will raise
        TypeError if the operations are not supported for the inputs.
    """
    return a * b


if __name__ == "__main__":
    # Start the MCP server using standard I/O transport so it can be
    # run as a subprocess or from the command line during development.
    mcp.run(transport="stdio")
