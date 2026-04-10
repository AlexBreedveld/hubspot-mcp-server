"""HubSpot MCP Server — main server module."""

from mcp.server.fastmcp import FastMCP

# Create the global MCP server instance that tool modules register against.
mcp = FastMCP("hubspot")

# Import all tool modules to register their @mcp.tool() decorators.
import hubspot_mcp_server.tools  # noqa: F401, E402


def main() -> None:
    """Entry point for the HubSpot MCP server."""
    mcp.run()


if __name__ == "__main__":
    main()
