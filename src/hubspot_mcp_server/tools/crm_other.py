"""CRM Other tool module for the HubSpot MCP Server.

Registers tools for CRM Users, Partner Clients, Partner Services,
IP Ranges (network origins), and generic CRM object access.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_USERS_BASE = "/crm/v3/objects/users"
_PARTNER_CLIENTS_BASE = "/crm/v3/objects/partner_clients"
_PARTNER_SERVICES_BASE = "/crm/v3/objects/partner_services"
_ORIGINS_BASE = "/meta/network-origins/2026-03"
_GENERIC_BASE = "/crm/objects/2026-03"


# ---------------------------------------------------------------------------
# CRM Users
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_crm_users_list(
    limit: int = 10,
    after: str | None = None,
    properties: list[str] | None = None,
) -> dict:
    """List HubSpot CRM user objects.

    CRM users represent HubSpot account users as CRM objects, with properties
    like hs_job_title, hs_standard_time_zone, hs_working_hours, and
    hs_availability_status.

    Args:
        limit: Number of users to return (default 10, max 100)
        after: Pagination cursor from previous response
        properties: List of property names to include in the response

    Returns:
        dict with 'results' array of user objects and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(_USERS_BASE, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_users_get(
    userId: str,
    properties: list[str] | None = None,
) -> dict:
    """Get a single HubSpot CRM user by ID.

    Args:
        userId: The CRM user object ID
        properties: List of property names to include in the response

    Returns:
        dict with the user object including id, properties, createdAt,
        updatedAt
    """
    client = get_client()
    params: dict = {}
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(
            f"{_USERS_BASE}/{userId}", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_users_create(
    properties: dict[str, str],
) -> dict:
    """Create a new HubSpot CRM user object.

    Settable properties include: hs_additional_phone, hs_availability_status,
    hs_job_title, hs_standard_time_zone, hs_working_hours.

    Note: hs_working_hours requires hs_standard_time_zone to be set first.
    Working hours format is a stringified JSON array:
    "[{\\"days\\":\\"MONDAY_TO_FRIDAY\\",\\"startMinute\\":540,\\"endMinute\\":1020}]"

    Valid day values: MONDAY_TO_FRIDAY, SATURDAY_SUNDAY, EVERY_DAY, or
    individual days MONDAY through SUNDAY.

    Args:
        properties: Dict of property name to value for the new user

    Returns:
        dict with the created user object
    """
    client = get_client()
    body: dict = {"properties": properties}
    try:
        return await client.post(_USERS_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_users_update(
    userId: str,
    properties: dict[str, str],
) -> dict:
    """Update an existing HubSpot CRM user object.

    Note: hs_working_hours requires hs_standard_time_zone to be set first.
    Working hours format is a stringified JSON array:
    "[{\\"days\\":\\"MONDAY_TO_FRIDAY\\",\\"startMinute\\":540,\\"endMinute\\":1020}]"

    Args:
        userId: The CRM user object ID
        properties: Dict of property name to new value

    Returns:
        dict with the updated user object
    """
    client = get_client()
    body: dict = {"properties": properties}
    try:
        return await client.patch(f"{_USERS_BASE}/{userId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_users_delete(userId: str) -> dict:
    """Archive (delete) a HubSpot CRM user object.

    Args:
        userId: The CRM user object ID to archive

    Returns:
        dict confirming the user was archived
    """
    client = get_client()
    try:
        await client.delete(f"{_USERS_BASE}/{userId}")
        return {"success": True, "message": f"User {userId} archived successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_users_search(
    filterGroups: list[dict[str, Any]] | None = None,
    query: str | None = None,
    properties: list[str] | None = None,
    limit: int = 10,
    after: str | None = None,
    sorts: list[dict[str, str]] | None = None,
) -> dict:
    """Search HubSpot CRM user objects with filters.

    Args:
        filterGroups: Filter groups for the search — each group contains
            a 'filters' array of {propertyName, operator, value} objects.
            Groups are OR'd together; filters within a group are AND'd.
        query: Free-text search string
        properties: Property names to include in results
        limit: Max results to return (default 10, max 100)
        after: Pagination cursor
        sorts: Sort specifications — [{propertyName, direction}]

    Returns:
        dict with 'total' count, 'results' array, and 'paging' info
    """
    client = get_client()
    body: dict = {"limit": limit}
    if filterGroups:
        body["filterGroups"] = filterGroups
    if query is not None:
        body["query"] = query
    if properties:
        body["properties"] = properties
    if after:
        body["after"] = after
    if sorts:
        body["sorts"] = sorts
    try:
        return await client.post(f"{_USERS_BASE}/search", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Partner Clients (read + update only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_partner_clients_list(
    limit: int = 10,
    after: str | None = None,
    properties: list[str] | None = None,
) -> dict:
    """List HubSpot partner client objects.

    Partner clients represent client accounts managed by HubSpot partners.
    This is a READ + UPDATE only resource — create and archive are not
    supported.

    Args:
        limit: Number of partner clients to return (default 10, max 100)
        after: Pagination cursor from previous response
        properties: List of property names to include in the response

    Returns:
        dict with 'results' array and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(_PARTNER_CLIENTS_BASE, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_clients_get(
    partnerClientId: str,
    properties: list[str] | None = None,
) -> dict:
    """Get a single HubSpot partner client by ID.

    Args:
        partnerClientId: The partner client object ID
        properties: List of property names to include

    Returns:
        dict with the partner client object
    """
    client = get_client()
    params: dict = {}
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(
            f"{_PARTNER_CLIENTS_BASE}/{partnerClientId}",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_clients_update(
    partnerClientId: str,
    properties: dict[str, str],
) -> dict:
    """Update a HubSpot partner client object.

    Args:
        partnerClientId: The partner client object ID
        properties: Dict of property name to new value

    Returns:
        dict with the updated partner client object
    """
    client = get_client()
    body: dict = {"properties": properties}
    try:
        return await client.patch(
            f"{_PARTNER_CLIENTS_BASE}/{partnerClientId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_clients_search(
    filterGroups: list[dict[str, Any]] | None = None,
    query: str | None = None,
    properties: list[str] | None = None,
    limit: int = 10,
    after: str | None = None,
    sorts: list[dict[str, str]] | None = None,
) -> dict:
    """Search HubSpot partner client objects.

    Args:
        filterGroups: Filter groups — each contains 'filters' array of
            {propertyName, operator, value}. Groups are OR'd; filters
            within a group are AND'd.
        query: Free-text search string
        properties: Property names to include in results
        limit: Max results (default 10, max 100)
        after: Pagination cursor
        sorts: Sort specifications — [{propertyName, direction}]

    Returns:
        dict with 'total', 'results', and 'paging'
    """
    client = get_client()
    body: dict = {"limit": limit}
    if filterGroups:
        body["filterGroups"] = filterGroups
    if query is not None:
        body["query"] = query
    if properties:
        body["properties"] = properties
    if after:
        body["after"] = after
    if sorts:
        body["sorts"] = sorts
    try:
        return await client.post(
            f"{_PARTNER_CLIENTS_BASE}/search", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_clients_batch_read(
    ids: list[dict[str, str]],
    properties: list[str] | None = None,
) -> dict:
    """Read multiple HubSpot partner clients in a single batch request.

    Args:
        ids: List of ID objects — e.g. [{"id": "123"}, {"id": "456"}]
        properties: Property names to include in results

    Returns:
        dict with 'results' array of partner client objects
    """
    client = get_client()
    body: dict = {"inputs": ids}
    if properties:
        body["properties"] = properties
    try:
        return await client.post(
            f"{_PARTNER_CLIENTS_BASE}/batch/read", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Partner Services (read + update only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_partner_services_list(
    limit: int = 10,
    after: str | None = None,
    properties: list[str] | None = None,
) -> dict:
    """List HubSpot partner service objects.

    Partner services represent services offered by HubSpot partners.
    This is a READ + UPDATE only resource — create and archive are not
    supported.

    Args:
        limit: Number of partner services to return (default 10, max 100)
        after: Pagination cursor from previous response
        properties: List of property names to include in the response

    Returns:
        dict with 'results' array and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(_PARTNER_SERVICES_BASE, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_services_get(
    partnerServiceId: str,
    properties: list[str] | None = None,
) -> dict:
    """Get a single HubSpot partner service by ID.

    Args:
        partnerServiceId: The partner service object ID
        properties: List of property names to include

    Returns:
        dict with the partner service object
    """
    client = get_client()
    params: dict = {}
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(
            f"{_PARTNER_SERVICES_BASE}/{partnerServiceId}",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_services_update(
    partnerServiceId: str,
    properties: dict[str, str],
) -> dict:
    """Update a HubSpot partner service object.

    Args:
        partnerServiceId: The partner service object ID
        properties: Dict of property name to new value

    Returns:
        dict with the updated partner service object
    """
    client = get_client()
    body: dict = {"properties": properties}
    try:
        return await client.patch(
            f"{_PARTNER_SERVICES_BASE}/{partnerServiceId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_services_search(
    filterGroups: list[dict[str, Any]] | None = None,
    query: str | None = None,
    properties: list[str] | None = None,
    limit: int = 10,
    after: str | None = None,
    sorts: list[dict[str, str]] | None = None,
) -> dict:
    """Search HubSpot partner service objects.

    Args:
        filterGroups: Filter groups — each contains 'filters' array of
            {propertyName, operator, value}. Groups are OR'd; filters
            within a group are AND'd.
        query: Free-text search string
        properties: Property names to include in results
        limit: Max results (default 10, max 100)
        after: Pagination cursor
        sorts: Sort specifications — [{propertyName, direction}]

    Returns:
        dict with 'total', 'results', and 'paging'
    """
    client = get_client()
    body: dict = {"limit": limit}
    if filterGroups:
        body["filterGroups"] = filterGroups
    if query is not None:
        body["query"] = query
    if properties:
        body["properties"] = properties
    if after:
        body["after"] = after
    if sorts:
        body["sorts"] = sorts
    try:
        return await client.post(
            f"{_PARTNER_SERVICES_BASE}/search", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_partner_services_batch_read(
    ids: list[dict[str, str]],
    properties: list[str] | None = None,
) -> dict:
    """Read multiple HubSpot partner services in a single batch request.

    Args:
        ids: List of ID objects — e.g. [{"id": "123"}, {"id": "456"}]
        properties: Property names to include in results

    Returns:
        dict with 'results' array of partner service objects
    """
    client = get_client()
    body: dict = {"inputs": ids}
    if properties:
        body["properties"] = properties
    try:
        return await client.post(
            f"{_PARTNER_SERVICES_BASE}/batch/read", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Origins / IP Ranges (Meta)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_ip_ranges_list() -> dict:
    """Get HubSpot IP address ranges with detailed metadata.

    Returns HubSpot IP ranges for allowlisting and firewall configuration.
    Each entry includes CIDR notation, description, direction (inbound/
    outbound), and which HubSpot service the range belongs to.

    Returns:
        dict with array of IP range objects containing cidr, description,
        direction, and service fields
    """
    client = get_client()
    try:
        return await client.get(f"{_ORIGINS_BASE}/ip-ranges")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_ip_ranges_simple() -> dict:
    """Get a simplified list of HubSpot IP address ranges.

    Returns a flat list of HubSpot IP ranges suitable for quick
    allowlisting/firewall configuration without detailed metadata.

    Returns:
        dict with a simplified array of IP ranges
    """
    client = get_client()
    try:
        return await client.get(f"{_ORIGINS_BASE}/ip-ranges/simple")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Generic CRM Objects (for object types not covered by specific tools)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_objects_list(
    objectType: str,
    limit: int = 10,
    after: str | None = None,
    properties: list[str] | None = None,
    archived: bool = False,
) -> dict:
    """List CRM objects of any type by name or object type ID.

    Use this for accessing CRM object types that don't have dedicated tools,
    including custom objects. For standard objects (contacts, companies,
    deals, tickets, etc.) prefer the dedicated hubspot_<type>_list tools.

    Args:
        objectType: The CRM object type name (e.g. "contacts", "companies")
            or object type ID (e.g. "0-1", "2-1234567" for custom objects)
        limit: Number of objects to return (default 10, max 100)
        after: Pagination cursor from previous response
        properties: List of property names to include in the response
        archived: Whether to include archived objects (default False)

    Returns:
        dict with 'results' array of objects and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit, "archived": archived}
    if after:
        params["after"] = after
    if properties:
        params["properties"] = ",".join(properties)
    try:
        return await client.get(
            f"{_GENERIC_BASE}/{objectType}", params=params
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_objects_get(
    objectType: str,
    objectId: str,
    properties: list[str] | None = None,
    associations: list[str] | None = None,
    archived: bool = False,
) -> dict:
    """Get a single CRM object of any type by its ID.

    Use this for accessing CRM object types that don't have dedicated tools,
    including custom objects.

    Args:
        objectType: The CRM object type name or object type ID
        objectId: The object's ID
        properties: List of property names to include in the response
        associations: List of associated object types to retrieve
        archived: Whether to include archived objects (default False)

    Returns:
        dict with the object including id, properties, createdAt, updatedAt,
        and optionally associations
    """
    client = get_client()
    params: dict = {"archived": archived}
    if properties:
        params["properties"] = ",".join(properties)
    if associations:
        params["associations"] = ",".join(associations)
    try:
        return await client.get(
            f"{_GENERIC_BASE}/{objectType}/{objectId}", params=params
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_objects_search(
    objectType: str,
    filterGroups: list[dict[str, Any]] | None = None,
    query: str | None = None,
    properties: list[str] | None = None,
    limit: int = 10,
    after: str | None = None,
    sorts: list[dict[str, str]] | None = None,
) -> dict:
    """Search CRM objects of any type with filters and full-text search.

    Use this for searching CRM object types that don't have dedicated tools,
    including custom objects.

    Args:
        objectType: The CRM object type name or object type ID
        filterGroups: Filter groups — each contains 'filters' array of
            {propertyName, operator, value}. Groups are OR'd; filters
            within a group are AND'd. Operators include: EQ, NEQ, LT, LTE,
            GT, GTE, CONTAINS_TOKEN, NOT_CONTAINS_TOKEN, IN, NOT_IN, etc.
        query: Free-text search string (searches default searchable
            properties)
        properties: Property names to include in results
        limit: Max results to return (default 10, max 100)
        after: Pagination cursor for next page
        sorts: Sort specifications — [{propertyName, direction}] where
            direction is ASC or DESC

    Returns:
        dict with 'total' count, 'results' array, and 'paging' info
    """
    client = get_client()
    body: dict = {"limit": limit}
    if filterGroups:
        body["filterGroups"] = filterGroups
    if query is not None:
        body["query"] = query
    if properties:
        body["properties"] = properties
    if after:
        body["after"] = after
    if sorts:
        body["sorts"] = sorts
    try:
        return await client.post(
            f"{_GENERIC_BASE}/{objectType}/search", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
