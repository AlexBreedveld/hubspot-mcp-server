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
        "HUBSPOT_APP_TOKEN": "pat-na1-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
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

This server uses HubSpot Private App tokens for authentication. The token is passed as a Bearer token in the `Authorization` header for all API requests.

**Required:** Set the `HUBSPOT_APP_TOKEN` environment variable before starting the server. The server will raise an error when a tool is first called if the token is not configured.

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

MIT
