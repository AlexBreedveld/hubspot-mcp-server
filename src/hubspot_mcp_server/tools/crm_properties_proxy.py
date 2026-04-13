"""Proxy tool consolidating all CRM property and property-group operations.

Replaces 15+ individual tools with a single parameterised ``hubspot_crm_properties``
MCP tool to reduce context-window usage.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_PROPS_BASE = "/crm/properties/2026-03"
_VALIDATIONS_BASE = "/crm/property-validations/2026-03"

_VALID_ACTIONS = frozenset({
    # property groups
    "list_groups", "get_group", "create_group", "update_group", "delete_group",
    # properties
    "list", "get", "create", "update", "delete",
    # batch
    "batch_create", "batch_read", "batch_update", "batch_archive",
})


@mcp.tool()
async def hubspot_crm_properties(
    action: str,
    object_type: str,
    property_name: str | None = None,
    group_name: str | None = None,
    body: dict | None = None,
    properties_list: list[str] | None = None,
    inputs: list[dict] | None = None,
    archived: bool = False,
) -> dict[str, Any]:
    """Manage CRM properties and property groups for any object type.

    Actions (property groups):
      list_groups  – List all property groups. Params: archived.
      get_group    – Get one group. Requires: group_name.
      create_group – Create a group. Requires: body {name, label, displayOrder?}.
      update_group – Update a group. Requires: group_name, body {label?, displayOrder?}.
      delete_group – Delete a group. Requires: group_name.

    Actions (properties):
      list   – List all properties. Params: archived.
      get    – Get one property. Requires: property_name.
      create – Create a property. Requires: body {name, label, type, fieldType, groupName, ...}.
      update – Update a property. Requires: property_name, body {label?, description?, ...}.
      delete – Delete a property. Requires: property_name.

    Actions (batch):
      batch_create  – Create many properties. Requires: inputs (list of property defs).
      batch_read    – Read many properties. Requires: inputs [{name},...]. Params: archived.
      batch_update  – (reserved) Pass inputs with property update dicts.
      batch_archive – Archive many properties. Requires: inputs [{name},...].

    Args:
        action: The operation to perform (see above).
        object_type: CRM object type (contacts, companies, deals, tickets, etc.).
        property_name: Internal property name (for get/update/delete).
        group_name: Property group name (for group operations).
        body: Full request body dict for create/update actions.
        properties_list: Property names for batch_read (alternative to inputs).
        inputs: List of input dicts for batch operations.
        archived: Include archived items (default False).
    """
    if action not in _VALID_ACTIONS:
        return {"error": f"Invalid action '{action}'. Must be one of: {sorted(_VALID_ACTIONS)}"}

    client = get_client()
    try:
        # -- Property Groups ------------------------------------------------
        if action == "list_groups":
            params: dict[str, Any] = {}
            if archived:
                params["archived"] = True
            return await client.get(
                f"{_PROPS_BASE}/{object_type}/groups", params=params or None,
            )

        if action == "get_group":
            if not group_name:
                return {"error": "group_name is required for get_group"}
            return await client.get(
                f"{_PROPS_BASE}/{object_type}/groups/{group_name}",
            )

        if action == "create_group":
            if not body:
                return {"error": "body is required for create_group (must contain name, label)"}
            return await client.post(
                f"{_PROPS_BASE}/{object_type}/groups", json=body,
            )

        if action == "update_group":
            if not group_name:
                return {"error": "group_name is required for update_group"}
            return await client.patch(
                f"{_PROPS_BASE}/{object_type}/groups/{group_name}",
                json=body or {},
            )

        if action == "delete_group":
            if not group_name:
                return {"error": "group_name is required for delete_group"}
            result = await client.delete(
                f"{_PROPS_BASE}/{object_type}/groups/{group_name}",
            )
            return result if result is not None else {"status": "deleted"}

        # -- Properties CRUD ------------------------------------------------
        if action == "list":
            params = {}
            if archived:
                params["archived"] = True
            return await client.get(
                f"{_PROPS_BASE}/{object_type}", params=params or None,
            )

        if action == "get":
            if not property_name:
                return {"error": "property_name is required for get"}
            return await client.get(
                f"{_PROPS_BASE}/{object_type}/{property_name}",
            )

        if action == "create":
            if not body:
                return {"error": "body is required for create (must contain name, label, type, fieldType, groupName)"}
            return await client.post(
                f"{_PROPS_BASE}/{object_type}", json=body,
            )

        if action == "update":
            if not property_name:
                return {"error": "property_name is required for update"}
            return await client.patch(
                f"{_PROPS_BASE}/{object_type}/{property_name}",
                json=body or {},
            )

        if action == "delete":
            if not property_name:
                return {"error": "property_name is required for delete"}
            result = await client.delete(
                f"{_PROPS_BASE}/{object_type}/{property_name}",
            )
            return result if result is not None else {"status": "deleted"}

        # -- Batch ----------------------------------------------------------
        if action == "batch_create":
            if not inputs:
                return {"error": "inputs is required for batch_create"}
            return await client.post(
                f"{_PROPS_BASE}/{object_type}/batch/create",
                json={"inputs": inputs},
            )

        if action == "batch_read":
            if not inputs and properties_list:
                inputs = [{"name": n} for n in properties_list]
            if not inputs:
                return {"error": "inputs or properties_list is required for batch_read"}
            payload: dict[str, Any] = {"inputs": inputs}
            if archived:
                payload["archived"] = True
            return await client.post(
                f"{_PROPS_BASE}/{object_type}/batch/read", json=payload,
            )

        if action == "batch_update":
            if not inputs:
                return {"error": "inputs is required for batch_update"}
            return await client.post(
                f"{_PROPS_BASE}/{object_type}/batch/update",
                json={"inputs": inputs},
            )

        if action == "batch_archive":
            if not inputs and properties_list:
                inputs = [{"name": n} for n in properties_list]
            if not inputs:
                return {"error": "inputs or properties_list is required for batch_archive"}
            result = await client.post(
                f"{_PROPS_BASE}/{object_type}/batch/archive",
                json={"inputs": inputs},
            )
            return result if result is not None else {"status": "archived"}

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}

    return {"error": f"Unhandled action '{action}'"}
