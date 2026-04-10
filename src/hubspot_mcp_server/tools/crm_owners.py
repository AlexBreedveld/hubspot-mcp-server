"""CRM Owners tool module for the HubSpot MCP Server.

Registers read-only tools for listing and retrieving HubSpot owners.
Owners correspond to HubSpot users who can be assigned as record owners
in the CRM. This is a READ-ONLY API — use the User Provisioning API to
create or delete users.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_BASE = "/crm/v3/owners"


@mcp.tool()
async def hubspot_owners_list(
    email: str | None = None,
    after: str | None = None,
    limit: int | None = None,
    archived: bool | None = None,
) -> dict:
    """List all HubSpot owners (users who can own CRM records).

    Owners correspond to HubSpot users. Each owner has properties like
    email, firstName, lastName, teams, and type (PERSON or QUEUE).
    This is a READ-ONLY API — use the User Provisioning API to create
    or delete users.

    Args:
        email: Filter owners by exact email address
        after: Pagination cursor from previous response's paging.next.after
        limit: Maximum number of owners to return (default 100)
        archived: When True, include archived (deactivated) owners

    Returns:
        dict with 'results' array of owner objects (id, email, firstName,
        lastName, userId, teams, type, createdAt, updatedAt) and optional
        'paging' for next page
    """
    client = get_client()
    params: dict = {}
    if email is not None:
        params["email"] = email
    if after is not None:
        params["after"] = after
    if limit is not None:
        params["limit"] = limit
    if archived is not None:
        params["archived"] = archived
    try:
        return await client.get(_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_owners_get(
    ownerId: str,
    idProperty: str | None = None,
) -> dict:
    """Get a single HubSpot owner by ID.

    Args:
        ownerId: The owner ID or user ID to look up
        idProperty: Which ID type is being used — "OWNER_ID" (default) or
            "USER_ID". Use "USER_ID" when looking up an owner by their
            HubSpot user ID rather than the owner record ID.

    Returns:
        dict with the owner object including id, email, firstName, lastName,
        userId, teams (with id, name, primary), type, createdAt, updatedAt,
        and archived status
    """
    client = get_client()
    params: dict = {}
    if idProperty is not None:
        params["idProperty"] = idProperty
    try:
        return await client.get(
            f"{_BASE}/{ownerId}", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
