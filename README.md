# HubSpot MCP Server

A comprehensive HubSpot MCP server covering all 100+ API categories, built with the [Model Context Protocol](https://modelcontextprotocol.io/) Python SDK.

## Overview

This server exposes HubSpot's full API surface as MCP tools, enabling AI assistants to interact with HubSpot CRM data, marketing tools, CMS, automation workflows, and more.

### Tool Categories

| Category | Description |
|---|---|
| **CRM Objects** | Manage contacts, companies, deals, tickets, and custom objects |
| **Engagements** | Notes, tasks, emails, calls, meetings |
| **Properties** | Create and manage object properties |
| **Associations** | Link objects together with typed associations |
| **Pipelines** | Manage deal and ticket pipelines and stages |
| **Lists** | Create and manage contact/company lists |
| **CMS** | Blog posts, pages, site search, URL redirects |
| **Marketing** | Marketing emails, campaigns, forms, transactional email |
| **Automation** | Workflows and workflow actions |
| **Conversations** | Inbox, threads, messages, channels |
| **Files** | File upload, management, and signed URLs |
| **Settings** | Users, teams, account info, business units |
| **Events** | Timeline events, behavioral events |
| **Webhooks** | Webhook subscriptions and settings |

## Tool Modes

The server supports two tool modes, controlled by the `HUBSPOT_TOOL_MODE` environment variable:

| Mode | Tools | Best For |
|---|---|---|
| `consolidated` (default) | 10 proxy tools | Open WebUI, token-limited clients |
| `legacy` | ~679 individual tools | Full granularity, clients that can handle many tools |

**Consolidated mode** groups related API operations into a small number of proxy tools (e.g., one `hubspot_crm` tool handles contacts, companies, deals, tickets, and custom objects). This dramatically reduces token usage in the tool listing, making it ideal for web-based clients like Open WebUI.

**Legacy mode** exposes every HubSpot API operation as its own tool, giving maximum granularity at the cost of a very large tool listing.

## Transport

The server transport is controlled by the `HUBSPOT_TRANSPORT` environment variable:

| Value | Description |
|---|---|
| `streamable-http` (default) | HTTP-based transport for Open WebUI and similar clients |
| `stdio` | Standard I/O transport for Claude Desktop and local CLI usage |

### Running as Streamable HTTP (Open WebUI)

```bash
export HUBSPOT_APP_TOKEN="pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
export HUBSPOT_MCP_TOKEN="your-secret-bearer-token"  # protects the MCP endpoint
export HUBSPOT_TRANSPORT="streamable-http"   # default, can be omitted
export HUBSPOT_TOOL_MODE="consolidated"      # default, can be omitted
hubspot-mcp-server
```

Then in Open WebUI: **Admin Settings → External Tools → + Add Server**, set Type to **MCP (Streamable HTTP)**, URL to `http://<host>:8000/mcp`, Auth to **Bearer**, and Key to `your-secret-bearer-token`.

### Running as stdio (Claude Desktop / local)

```bash
export HUBSPOT_APP_TOKEN="pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
export HUBSPOT_TRANSPORT="stdio"
export HUBSPOT_TOOL_MODE="legacy"            # or "consolidated"
hubspot-mcp-server
```

### Environment Variables Summary

| Variable | Default | Description |
|---|---|---|
| `HUBSPOT_APP_TOKEN` | *(required)* | HubSpot Private App token for HubSpot API calls |
| `HUBSPOT_MCP_TOKEN` | *(optional)* | Bearer token to protect the MCP endpoint (Streamable HTTP only) |
| `HUBSPOT_TRANSPORT` | `streamable-http` | MCP transport: `streamable-http` or `stdio` |
| `HUBSPOT_TOOL_MODE` | `consolidated` | Tool loading mode: `consolidated` or `legacy` |
| `HUBSPOT_MCP_HOST` | `0.0.0.0` | Host to bind the HTTP server to |
| `HUBSPOT_MCP_PORT` | `8000` | Port for the HTTP server |
| `HUBSPOT_MCP_SERVER_URL` | `http://{host}:{port}` | Public URL of the server (used in auth metadata) |

## Setup

### 1. Install

```bash
pip install .
```

Or for development:

```bash
pip install -e .
```

### 2. Configure Authentication

This server authenticates to HubSpot using a **Private App token**. Create one in your HubSpot account under **Settings → Integrations → Private Apps**.

Set the token as an environment variable:

```bash
export HUBSPOT_APP_TOKEN="pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
```

> **Note:** The `HUBSPOT_APP_TOKEN` must be a HubSpot Private App token with the appropriate scopes for the APIs you intend to use.

### 3. Run the Server

#### Directly via Python

```bash
python -m hubspot_mcp_server
```

#### Via the installed entry point

```bash
hubspot-mcp-server
```

## MCP Client Configuration

### Claude Desktop

Add to your Claude Desktop configuration (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "hubspot": {
      "command": "python",
      "args": ["-m", "hubspot_mcp_server"],
      "env": {
        "HUBSPOT_APP_TOKEN": "pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
        "HUBSPOT_TRANSPORT": "stdio",
        "HUBSPOT_TOOL_MODE": "consolidated"
      }
    }
  }
}
```

### Generic MCP Client

```json
{
  "command": "hubspot-mcp-server",
  "env": {
    "HUBSPOT_APP_TOKEN": "pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
  }
}
```

## Authentication

### HubSpot API Authentication

This server uses HubSpot Private App tokens to authenticate with the HubSpot API. The token is passed as a Bearer token in the `Authorization` header for all API requests.

**Required:** Set the `HUBSPOT_APP_TOKEN` environment variable before starting the server. The server will raise an error when a tool is first called if the token is not configured.

### MCP Endpoint Authentication (Bearer Token)

When using Streamable HTTP transport, you can protect the MCP endpoint with bearer token authentication per the MCP specification. Set `HUBSPOT_MCP_TOKEN` to require all MCP clients to send a matching `Authorization: Bearer <token>` header.

```bash
export HUBSPOT_MCP_TOKEN="your-secret-bearer-token"
```

When set, requests without a valid bearer token receive a `401 Unauthorized` response with a `WWW-Authenticate: Bearer` header. When not set, the endpoint accepts unauthenticated requests.

This is ignored for `stdio` transport (which doesn't use HTTP).

### Required Scopes

Depending on which tools you use, your Private App may need various scopes such as:

- `crm.objects.contacts.read` / `crm.objects.contacts.write`
- `crm.objects.companies.read` / `crm.objects.companies.write`
- `crm.objects.deals.read` / `crm.objects.deals.write`
- `content` (for CMS)
- `automation` (for workflows)
- `conversations.read` / `conversations.write`
- And others as needed for specific API endpoints

Refer to the [HubSpot API documentation](https://developers.hubspot.com/docs/api/overview) for detailed scope requirements per endpoint.

## Development

```bash
# Install in development mode
pip install -e .

# Run the server
python -m hubspot_mcp_server
```

## License

GPLv3
