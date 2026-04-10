"""Webhooks tool module for the HubSpot MCP Server.

Registers tools for Webhook Settings, Subscriptions, and OAuth token
introspection / revocation.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_WH_BASE = "/webhooks/2026-03"
_OAUTH_BASE = "/oauth/2026-03"


# ---------------------------------------------------------------------------
# Webhook Settings
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_webhooks_settings_get(appId: str) -> dict:
    """Get webhook settings for an app.

    Args:
        appId: The HubSpot app ID
    """
    client = get_client()
    try:
        return await client.get(f"{_WH_BASE}/{appId}/settings")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_settings_update(
    appId: str,
    targetUrl: str,
    throttling: dict | None = None,
) -> dict:
    """Update webhook settings for an app.

    Args:
        appId: The HubSpot app ID
        targetUrl: The URL that HubSpot will send webhook events to
        throttling: Optional throttling config with 'period' and
            'maxConcurrentRequests' keys
    """
    client = get_client()
    body: dict = {"targetUrl": targetUrl}
    if throttling is not None:
        body["throttling"] = throttling
    try:
        return await client.put(
            f"{_WH_BASE}/{appId}/settings", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_settings_delete(appId: str) -> dict:
    """Delete webhook settings for an app.

    Args:
        appId: The HubSpot app ID
    """
    client = get_client()
    try:
        await client.delete(f"{_WH_BASE}/{appId}/settings")
        return {
            "success": True,
            "message": f"Webhook settings for app {appId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Webhook Subscriptions
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_webhooks_subscriptions_list(appId: str) -> dict:
    """List webhook subscriptions for an app.

    Args:
        appId: The HubSpot app ID
    """
    client = get_client()
    try:
        return await client.get(f"{_WH_BASE}/{appId}/subscriptions")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_subscriptions_get(
    appId: str,
    subscriptionId: int,
) -> dict:
    """Get a single webhook subscription.

    Args:
        appId: The HubSpot app ID
        subscriptionId: The subscription ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(
            f"{_WH_BASE}/{appId}/subscriptions/{subscriptionId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_subscriptions_create(
    appId: str,
    eventType: str,
    propertyName: str | None = None,
    active: bool | None = None,
) -> dict:
    """Create a webhook subscription.

    eventType examples: contact.creation, contact.deletion,
    contact.propertyChange, deal.creation, deal.deletion,
    deal.propertyChange, company.creation, company.propertyChange, etc.

    Args:
        appId: The HubSpot app ID
        eventType: The event type to subscribe to
        propertyName: Required for propertyChange events — the property to
            watch for changes
        active: Whether the subscription should be active immediately
    """
    client = get_client()
    body: dict = {"eventType": eventType}
    if propertyName is not None:
        body["propertyName"] = propertyName
    if active is not None:
        body["active"] = active
    try:
        return await client.post(
            f"{_WH_BASE}/{appId}/subscriptions", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_subscriptions_update(
    appId: str,
    subscriptionId: int,
    active: bool | None = None,
) -> dict:
    """Update a webhook subscription.

    Args:
        appId: The HubSpot app ID
        subscriptionId: The subscription ID to update
        active: Whether the subscription should be active
    """
    client = get_client()
    body: dict = {}
    if active is not None:
        body["active"] = active
    try:
        return await client.patch(
            f"{_WH_BASE}/{appId}/subscriptions/{subscriptionId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_subscriptions_delete(
    appId: str,
    subscriptionId: int,
) -> dict:
    """Delete a webhook subscription.

    Args:
        appId: The HubSpot app ID
        subscriptionId: The subscription ID to delete
    """
    client = get_client()
    try:
        await client.delete(
            f"{_WH_BASE}/{appId}/subscriptions/{subscriptionId}"
        )
        return {
            "success": True,
            "message": (
                f"Subscription {subscriptionId} deleted successfully"
            ),
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_webhooks_subscriptions_batch_update(
    appId: str,
    inputs: list[dict],
) -> dict:
    """Batch update webhook subscriptions.

    Args:
        appId: The HubSpot app ID
        inputs: List of subscription update dicts, each containing at
            minimum a subscription identifier and fields to update
    """
    client = get_client()
    body: dict = {"inputs": inputs}
    try:
        return await client.post(
            f"{_WH_BASE}/{appId}/subscriptions/batch/update", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# OAuth
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_oauth_token_introspect(token: str) -> dict:
    """Check if an OAuth token is active and get its metadata.

    Args:
        token: The OAuth access or refresh token to introspect
    """
    client = get_client()
    body: dict = {"token": token}
    try:
        return await client.post(
            f"{_OAUTH_BASE}/token/introspect", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_oauth_token_revoke(token: str) -> dict:
    """Revoke an OAuth access or refresh token.

    Args:
        token: The OAuth access or refresh token to revoke
    """
    client = get_client()
    body: dict = {"token": token}
    try:
        return await client.post(
            f"{_OAUTH_BASE}/token/revoke", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
