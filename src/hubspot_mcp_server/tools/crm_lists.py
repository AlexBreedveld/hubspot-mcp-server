"""CRM Lists tool module for the HubSpot MCP Server.

Registers tools for managing HubSpot lists (static, dynamic, snapshot),
including CRUD operations, membership management, and batch reads.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_BASE = "/crm/lists/2026-03"


# ---------------------------------------------------------------------------
# List CRUD
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_lists_list(
    query: str | None = None,
    processingTypes: list[str] | None = None,
    limit: int | None = None,
    offset: int | None = None,
) -> dict:
    """Search / list HubSpot CRM lists.

    Uses the POST search endpoint internally. Pass no arguments to retrieve
    all lists, or narrow results with filters.

    Args:
        query: Free-text search string to filter list names
        processingTypes: Filter by processing type — DYNAMIC (auto-updated
            by filters), MANUAL (manually managed), or SNAPSHOT (fixed at
            creation). Can pass multiple values.
        limit: Maximum number of lists to return
        offset: Pagination offset

    Returns:
        dict with 'lists' array of list objects and paging information
    """
    client = get_client()
    body: dict = {}
    if query is not None:
        body["query"] = query
    if processingTypes:
        body["processingTypes"] = processingTypes
    if limit is not None:
        body["count"] = limit
    if offset is not None:
        body["offset"] = offset
    try:
        return await client.post(f"{_BASE}/search", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_get(
    listId: str,
    includeFilters: bool | None = None,
) -> dict:
    """Get a single HubSpot list by ID.

    Args:
        listId: The ID of the list to retrieve
        includeFilters: When True, include the filter branch definition in
            the response (useful for DYNAMIC lists)

    Returns:
        dict with list details including name, objectTypeId, processingType,
        createdAt, updatedAt, and optionally filterBranch
    """
    client = get_client()
    params: dict = {}
    if includeFilters is not None:
        params["includeFilters"] = includeFilters
    try:
        return await client.get(f"{_BASE}/{listId}", params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_get_by_name(
    objectTypeId: str,
    listName: str,
) -> dict:
    """Fetch a HubSpot list by its name and object type.

    Args:
        objectTypeId: The CRM object type ID the list belongs to —
            e.g. "0-1" for contacts, "0-2" for companies, "0-3" for deals
        listName: The exact name of the list

    Returns:
        dict with the matching list object
    """
    client = get_client()
    try:
        return await client.get(
            f"{_BASE}/object-type-id/{objectTypeId}/name/{listName}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_create(
    name: str,
    objectTypeId: str,
    processingType: str,
    filterBranch: dict | None = None,
    listFolderId: int | None = None,
) -> dict:
    """Create a new HubSpot list.

    Processing types:
    - DYNAMIC — automatically updated based on filter criteria (filterBranch
      required)
    - MANUAL — records are added/removed manually
    - SNAPSHOT — a one-time snapshot of matching records at creation time

    Args:
        name: Display name for the list
        objectTypeId: CRM object type — e.g. "0-1" for contacts, "0-2" for
            companies, "0-3" for deals
        processingType: DYNAMIC, MANUAL, or SNAPSHOT
        filterBranch: Filter definition (required for DYNAMIC lists). Contains
            filterBranchType, filterBranchOperator, and filters/filterBranches.
        listFolderId: Folder ID to place the list in

    Returns:
        dict with the created list object including its new ID
    """
    client = get_client()
    body: dict = {
        "name": name,
        "objectTypeId": objectTypeId,
        "processingType": processingType,
    }
    if filterBranch is not None:
        body["filterBranch"] = filterBranch
    if listFolderId is not None:
        body["listFolderId"] = listFolderId
    try:
        return await client.post(_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_update(
    listId: str,
    name: str | None = None,
    processingType: str | None = None,
) -> dict:
    """Update an existing HubSpot list's name or processing type.

    Args:
        listId: The ID of the list to update
        name: New display name for the list
        processingType: New processing type — DYNAMIC, MANUAL, or SNAPSHOT

    Returns:
        dict with the updated list object
    """
    client = get_client()
    body: dict = {}
    if name is not None:
        body["name"] = name
    if processingType is not None:
        body["processingType"] = processingType
    try:
        return await client.put(f"{_BASE}/{listId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_delete(listId: str) -> dict:
    """Delete a HubSpot list.

    Deleted lists can be restored within a limited time window using the
    restore endpoint.

    Args:
        listId: The ID of the list to delete

    Returns:
        dict confirming deletion (empty on success)
    """
    client = get_client()
    try:
        await client.delete(f"{_BASE}/{listId}")
        return {"success": True, "message": f"List {listId} deleted successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_restore(listId: str) -> dict:
    """Restore a previously deleted HubSpot list.

    Args:
        listId: The ID of the deleted list to restore

    Returns:
        dict confirming the list was restored
    """
    client = get_client()
    try:
        await client.post(f"{_BASE}/{listId}/restore")
        return {"success": True, "message": f"List {listId} restored successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_update_filters(
    listId: str,
    filterBranch: dict,
) -> dict:
    """Update the filter definition of a DYNAMIC HubSpot list.

    This replaces the entire filter branch definition. Only applicable to
    lists with processingType DYNAMIC.

    Args:
        listId: The ID of the dynamic list to update
        filterBranch: The new filter branch definition containing
            filterBranchType, filterBranchOperator, and filters/filterBranches

    Returns:
        dict with the updated list object
    """
    client = get_client()
    body: dict = {"filterBranch": filterBranch}
    try:
        return await client.put(
            f"{_BASE}/{listId}/update-list-filters", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# List Memberships
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_lists_memberships_get(
    listId: str,
    after: str | None = None,
    limit: int | None = None,
) -> dict:
    """Get the record IDs that are members of a HubSpot list.

    Args:
        listId: The ID of the list
        after: Pagination cursor from previous response
        limit: Maximum number of membership records to return

    Returns:
        dict with 'results' array of record IDs and optional 'paging' cursor
    """
    client = get_client()
    params: dict = {}
    if after is not None:
        params["after"] = after
    if limit is not None:
        params["limit"] = limit
    try:
        return await client.get(
            f"{_BASE}/{listId}/memberships", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_memberships_add(
    listId: str,
    recordIds: list[str],
) -> dict:
    """Add records to a MANUAL HubSpot list.

    Args:
        listId: The ID of the manual list
        recordIds: List of CRM record IDs to add as members

    Returns:
        dict confirming which records were added
    """
    client = get_client()
    try:
        return await client.put(
            f"{_BASE}/{listId}/memberships/add",
            json=recordIds,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_memberships_remove(
    listId: str,
    recordIds: list[str],
) -> dict:
    """Remove records from a MANUAL HubSpot list.

    Args:
        listId: The ID of the manual list
        recordIds: List of CRM record IDs to remove from the list

    Returns:
        dict confirming which records were removed
    """
    client = get_client()
    try:
        return await client.put(
            f"{_BASE}/{listId}/memberships/remove",
            json=recordIds,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_memberships_add_and_remove(
    listId: str,
    recordIdsToAdd: list[str],
    recordIdsToRemove: list[str],
) -> dict:
    """Atomically add and remove records from a MANUAL HubSpot list.

    Both operations happen in a single request to avoid inconsistent states.

    Args:
        listId: The ID of the manual list
        recordIdsToAdd: List of CRM record IDs to add
        recordIdsToRemove: List of CRM record IDs to remove

    Returns:
        dict confirming which records were added and removed
    """
    client = get_client()
    body: dict = {
        "recordIdsToAdd": recordIdsToAdd,
        "recordIdsToRemove": recordIdsToRemove,
    }
    try:
        return await client.put(
            f"{_BASE}/{listId}/memberships/add-and-remove", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_lists_memberships_remove_all(listId: str) -> dict:
    """Remove ALL records from a HubSpot list.

    This clears the entire membership of the list. Use with caution.

    Args:
        listId: The ID of the list to clear

    Returns:
        dict confirming all memberships were removed
    """
    client = get_client()
    try:
        await client.delete(f"{_BASE}/{listId}/memberships/remove-all")
        return {
            "success": True,
            "message": f"All memberships removed from list {listId}",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Batch
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_lists_batch_read(listIds: list[str]) -> dict:
    """Fetch multiple HubSpot lists in a single batch request.

    Args:
        listIds: List of list IDs to retrieve

    Returns:
        dict with 'lists' array of matching list objects
    """
    client = get_client()
    body: dict = {"listIds": listIds}
    try:
        return await client.post(f"{_BASE}/batch/read", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
