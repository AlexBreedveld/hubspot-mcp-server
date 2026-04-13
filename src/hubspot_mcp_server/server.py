"""HubSpot MCP Server — main server module."""

import os

from mcp.server.fastmcp import FastMCP

from hubspot_mcp_server.auth import build_auth_params

# Transport: "streamable-http" (default, for Open WebUI) or "stdio" (for Claude Desktop/local)
_TRANSPORT = os.environ.get("HUBSPOT_TRANSPORT", "streamable-http")

# Build auth kwargs only when a bearer token is configured and transport is HTTP-based.
_auth_kwargs = build_auth_params() if _TRANSPORT != "stdio" else {}

# Create the global MCP server instance that tool modules register against.
mcp = FastMCP(
    "hubspot",
    host=os.environ.get("HUBSPOT_MCP_HOST", "0.0.0.0"),
    port=int(os.environ.get("HUBSPOT_MCP_PORT", "8000")),
    **_auth_kwargs,
)

# Import all tool modules to register their @mcp.tool() decorators.
import hubspot_mcp_server.tools  # noqa: F401, E402


def main() -> None:
    """Entry point for the HubSpot MCP server."""
    mcp.run(transport=_TRANSPORT)


if __name__ == "__main__":
    main()
