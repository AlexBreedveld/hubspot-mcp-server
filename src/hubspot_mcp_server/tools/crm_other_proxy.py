"""Proxy tool consolidating owners, lists, imports, exports, and CRM users.

Replaces ~30 individual tools from crm_owners, crm_lists, crm_imports_exports,
and the users section of crm_other into a single ``hubspot_crm_other`` MCP tool.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_OWNERS_BASE = "/crm/v3/owners"
_LISTS_BASE = "/crm/lists/2026-03"
_IMPORTS_BASE = "/crm/imports/v3/imports"
_EXPORTS_BASE = "/crm/exports/2026-03/export"
_LIMITS_BASE = "/crm/limits-tracking/2026-03"
_USERS_BASE = "/crm/v3/objects/users"

_RESOURCE_ACTIONS: dict[str, frozenset[str]] = {
    "owners": frozenset({"list", "get"}),
    "lists": frozenset({
        "list", "get", "get_by_name", "create", "update", "delete", "restore",
        "update_filters",
        "memberships_get", "memberships_add", "memberships_remove",
        "memberships_add_and_remove", "memberships_remove_all",
        "batch_read",
    }),
    "imports": frozenset({"list", "get", "cancel", "errors", "info"}),
    "exports": frozenset({"start", "status"}),
    "limits": frozenset({"list", "get"}),
    "users": frozenset({"list", "get", "create", "update", "delete", "search"}),
}


@mcp.tool()
async def hubspot_crm_other(
    resource: str,
    action: str,
    object_id: str | None = None,
    body: dict | None = None,
    limit: int | None = None,
    after: str | None = None,
    # owner-specific
    email: str | None = None,
    id_property: str | None = None,
    archived: bool | None = None,
    # list-specific
    object_type_id: str | None = None,
    list_ids: list[str] | None = None,
    object_ids: list[str] | None = None,
    # search
    query: str | None = None,
    filter_branch: dict | None = None,
) -> dict[str, Any]:
    """Manage CRM owners, lists, imports, exports, limits, and users.

    resource → actions:
      owners  → list, get
      lists   → list, get, get_by_name, create, update, delete, restore,
                update_filters, memberships_get, memberships_add,
                memberships_remove, memberships_add_and_remove,
                memberships_remove_all, batch_read
      imports → list, get, cancel, errors, info
      exports → start, status
      limits  → list, get
      users   → list, get, create, update, delete, search

    Common params: object_id (resource ID), body (request body), limit, after.
    Owner params: email, id_property, archived.
    List params: object_type_id, list_ids, object_ids, query, filter_branch.

    Args:
        resource: Resource type (owners, lists, imports, exports, limits, users).
        action: Operation (varies by resource — see above).
        object_id: Resource-specific ID (owner ID, list ID, import ID, task ID, user ID).
        body: Request body for create/update operations.
        limit: Pagination limit.
        after: Pagination cursor.
        email: Filter owners by email.
        id_property: Owner ID type — OWNER_ID (default) or USER_ID.
        archived: Include archived items.
        object_type_id: CRM object type ID for lists (e.g. "0-1" contacts).
        list_ids: List IDs for batch_read.
        object_ids: Record IDs for membership operations.
        query: Search/filter string.
        filter_branch: Filter definition for dynamic list updates.
    """
    if resource not in _RESOURCE_ACTIONS:
        return {"error": f"Invalid resource '{resource}'. Must be one of: {sorted(_RESOURCE_ACTIONS)}"}
    valid = _RESOURCE_ACTIONS[resource]
    if action not in valid:
        return {"error": f"Invalid action '{action}' for resource '{resource}'. Must be one of: {sorted(valid)}"}

    client = get_client()
    try:
        # ----------------------------------------------------------------
        # OWNERS
        # ----------------------------------------------------------------
        if resource == "owners":
            if action == "list":
                params: dict[str, Any] = {}
                if email is not None:
                    params["email"] = email
                if after is not None:
                    params["after"] = after
                if limit is not None:
                    params["limit"] = limit
                if archived is not None:
                    params["archived"] = archived
                return await client.get(_OWNERS_BASE, params=params or None)

            # get
            if not object_id:
                return {"error": "object_id (owner ID) is required for owners/get"}
            params = {}
            if id_property is not None:
                params["idProperty"] = id_property
            return await client.get(
                f"{_OWNERS_BASE}/{object_id}", params=params or None,
            )

        # ----------------------------------------------------------------
        # LISTS
        # ----------------------------------------------------------------
        if resource == "lists":
            if action == "list":
                search_body: dict[str, Any] = {}
                if query is not None:
                    search_body["query"] = query
                if limit is not None:
                    search_body["count"] = limit
                return await client.post(f"{_LISTS_BASE}/search", json=search_body)

            if action == "get":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/get"}
                return await client.get(f"{_LISTS_BASE}/{object_id}")

            if action == "get_by_name":
                if not object_type_id or not query:
                    return {"error": "object_type_id and query (list name) required for lists/get_by_name"}
                return await client.get(
                    f"{_LISTS_BASE}/object-type-id/{object_type_id}/name/{query}",
                )

            if action == "create":
                if not body:
                    return {"error": "body is required for lists/create (name, objectTypeId, processingType)"}
                return await client.post(_LISTS_BASE, json=body)

            if action == "update":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/update"}
                return await client.put(
                    f"{_LISTS_BASE}/{object_id}", json=body or {},
                )

            if action == "delete":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/delete"}
                await client.delete(f"{_LISTS_BASE}/{object_id}")
                return {"success": True, "message": f"List {object_id} deleted"}

            if action == "restore":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/restore"}
                await client.post(f"{_LISTS_BASE}/{object_id}/restore")
                return {"success": True, "message": f"List {object_id} restored"}

            if action == "update_filters":
                if not object_id or not filter_branch:
                    return {"error": "object_id and filter_branch required for lists/update_filters"}
                return await client.put(
                    f"{_LISTS_BASE}/{object_id}/update-list-filters",
                    json={"filterBranch": filter_branch},
                )

            # Memberships
            if action == "memberships_get":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/memberships_get"}
                params = {}
                if after is not None:
                    params["after"] = after
                if limit is not None:
                    params["limit"] = limit
                return await client.get(
                    f"{_LISTS_BASE}/{object_id}/memberships",
                    params=params or None,
                )

            if action == "memberships_add":
                if not object_id or not object_ids:
                    return {"error": "object_id and object_ids required for lists/memberships_add"}
                return await client.put(
                    f"{_LISTS_BASE}/{object_id}/memberships/add",
                    json=object_ids,
                )

            if action == "memberships_remove":
                if not object_id or not object_ids:
                    return {"error": "object_id and object_ids required for lists/memberships_remove"}
                return await client.put(
                    f"{_LISTS_BASE}/{object_id}/memberships/remove",
                    json=object_ids,
                )

            if action == "memberships_add_and_remove":
                if not object_id or not body:
                    return {"error": "object_id and body {recordIdsToAdd, recordIdsToRemove} required"}
                return await client.put(
                    f"{_LISTS_BASE}/{object_id}/memberships/add-and-remove",
                    json=body,
                )

            if action == "memberships_remove_all":
                if not object_id:
                    return {"error": "object_id (list ID) is required for lists/memberships_remove_all"}
                await client.delete(
                    f"{_LISTS_BASE}/{object_id}/memberships/remove-all",
                )
                return {"success": True, "message": f"All memberships removed from list {object_id}"}

            if action == "batch_read":
                if not list_ids:
                    return {"error": "list_ids is required for lists/batch_read"}
                return await client.post(
                    f"{_LISTS_BASE}/batch/read", json={"listIds": list_ids},
                )

        # ----------------------------------------------------------------
        # IMPORTS
        # ----------------------------------------------------------------
        if resource == "imports":
            if action == "list":
                params = {}
                if after is not None:
                    params["after"] = after
                if limit is not None:
                    params["limit"] = limit
                return await client.get(_IMPORTS_BASE, params=params or None)

            if action == "get":
                if not object_id:
                    return {"error": "object_id (import ID) is required for imports/get"}
                return await client.get(f"{_IMPORTS_BASE}/{object_id}")

            if action == "cancel":
                if not object_id:
                    return {"error": "object_id (import ID) is required for imports/cancel"}
                return await client.post(f"{_IMPORTS_BASE}/{object_id}/cancel")

            if action == "errors":
                if not object_id:
                    return {"error": "object_id (import ID) is required for imports/errors"}
                return await client.get(f"{_IMPORTS_BASE}/{object_id}/errors")

            if action == "info":
                return {
                    "info": (
                        "Starting a CRM import requires a multipart/form-data file upload "
                        "which cannot be done through MCP. Use the HubSpot UI or a direct "
                        "API call. Use imports/list, imports/get, imports/errors, and "
                        "imports/cancel to manage existing imports."
                    )
                }

        # ----------------------------------------------------------------
        # EXPORTS
        # ----------------------------------------------------------------
        if resource == "exports":
            if action == "start":
                if not body:
                    return {"error": "body is required for exports/start (exportName, exportType, format, objectType)"}
                return await client.post(f"{_EXPORTS_BASE}/async", json=body)

            if action == "status":
                if not object_id:
                    return {"error": "object_id (task ID) is required for exports/status"}
                return await client.get(
                    f"{_EXPORTS_BASE}/async/tasks/{object_id}/status",
                )

        # ----------------------------------------------------------------
        # LIMITS
        # ----------------------------------------------------------------
        if resource == "limits":
            if action == "list":
                return await client.get(f"{_LIMITS_BASE}/categories")

            # get
            if not object_id or not query:
                return {"error": "object_id (limitCategory) and query (objectType) required for limits/get"}
            return await client.get(f"{_LIMITS_BASE}/{object_id}/{query}")

        # ----------------------------------------------------------------
        # USERS
        # ----------------------------------------------------------------
        if resource == "users":
            if action == "list":
                params = {"limit": limit or 10}
                if after:
                    params["after"] = after
                return await client.get(_USERS_BASE, params=params)

            if action == "get":
                if not object_id:
                    return {"error": "object_id (user ID) is required for users/get"}
                return await client.get(f"{_USERS_BASE}/{object_id}")

            if action == "create":
                if not body:
                    return {"error": "body is required for users/create (must contain properties dict)"}
                return await client.post(_USERS_BASE, json=body)

            if action == "update":
                if not object_id:
                    return {"error": "object_id (user ID) is required for users/update"}
                if not body:
                    return {"error": "body is required for users/update (must contain properties dict)"}
                return await client.patch(
                    f"{_USERS_BASE}/{object_id}", json=body,
                )

            if action == "delete":
                if not object_id:
                    return {"error": "object_id (user ID) is required for users/delete"}
                await client.delete(f"{_USERS_BASE}/{object_id}")
                return {"success": True, "message": f"User {object_id} archived"}

            if action == "search":
                search_body = {"limit": limit or 10}
                if query is not None:
                    search_body["query"] = query
                if after:
                    search_body["after"] = after
                if body:
                    # Allow passing filterGroups, properties, sorts via body
                    search_body.update(body)
                return await client.post(
                    f"{_USERS_BASE}/search", json=search_body,
                )

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}

    return {"error": f"Unhandled resource/action: {resource}/{action}"}
