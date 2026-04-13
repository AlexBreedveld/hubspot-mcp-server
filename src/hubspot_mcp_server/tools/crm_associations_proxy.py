"""Proxy tool consolidating all CRM association operations into one MCP tool."""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

OBJECTS_BASE = "/crm/objects/2026-03"
ASSOC_BASE = "/crm/associations/2026-03"

_VALID_ACTIONS = frozenset({
    "list", "create", "delete", "list_definitions",
    "batch_create", "batch_delete", "batch_read",
})


@mcp.tool()
async def hubspot_crm_associations(
    action: str,
    from_object_type: str,
    to_object_type: str,
    from_object_id: str | None = None,
    to_object_id: str | None = None,
    association_type_id: int | None = None,
    association_category: str | None = None,
    inputs: list[dict] | None = None,
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """Manage HubSpot CRM associations between objects.

    Actions & required params:
      list             — from_object_id*, to associations of to_object_type.
                         Optional: limit, after.
      create           — from_object_id*, to_object_id*. If association_type_id
                         and association_category are given, creates a labelled
                         association; otherwise creates the default association.
      delete           — from_object_id*, to_object_id*. Deletes ALL associations
                         between the two objects.
      list_definitions — Lists association labels/types between the two object types.
      batch_create     — inputs* (list of {from:{id}, to:{id}, types:[...]}).
                         If inputs lack "types", creates default associations.
      batch_delete     — inputs* (list of {from:{id}, to:{id}}).
      batch_read       — inputs* (list of {id:"..."}) reads associations for
                         multiple source objects.

    (* = required for that action)

    Examples:
      List:  action="list", from_object_type="contacts",
             from_object_id="123", to_object_type="deals"
      Create default: action="create", from_object_type="contacts",
             from_object_id="123", to_object_type="companies",
             to_object_id="456"
    """
    if action not in _VALID_ACTIONS:
        return {
            "error": f"Invalid action '{action}'. "
            f"Must be one of: {', '.join(sorted(_VALID_ACTIONS))}"
        }

    client = get_client()

    try:
        if action == "list":
            if not from_object_id:
                return {"error": "from_object_id is required for 'list'"}
            params: dict[str, Any] = {}
            if after is not None:
                params["after"] = after
            if limit is not None:
                params["limit"] = limit
            return await client.get(  # type: ignore[return-value]
                f"{OBJECTS_BASE}/{from_object_type}/{from_object_id}"
                f"/associations/{to_object_type}",
                params=params or None,
            )

        if action == "create":
            if not from_object_id:
                return {"error": "from_object_id is required for 'create'"}
            if not to_object_id:
                return {"error": "to_object_id is required for 'create'"}
            if association_type_id is not None and association_category is not None:
                # Labelled association
                body: Any = [
                    {
                        "associationCategory": association_category,
                        "associationTypeId": association_type_id,
                    }
                ]
                return await client.put(  # type: ignore[return-value]
                    f"{OBJECTS_BASE}/{from_object_type}/{from_object_id}"
                    f"/associations/{to_object_type}/{to_object_id}",
                    json=body,
                )
            # Default association
            return await client.put(  # type: ignore[return-value]
                f"{OBJECTS_BASE}/{from_object_type}/{from_object_id}"
                f"/associations/default/{to_object_type}/{to_object_id}",
            )

        if action == "delete":
            if not from_object_id:
                return {"error": "from_object_id is required for 'delete'"}
            if not to_object_id:
                return {"error": "to_object_id is required for 'delete'"}
            result = await client.delete(
                f"{OBJECTS_BASE}/{from_object_type}/{from_object_id}"
                f"/associations/{to_object_type}/{to_object_id}",
            )
            return result if result is not None else {"status": "deleted"}  # type: ignore[return-value]

        if action == "list_definitions":
            return await client.get(  # type: ignore[return-value]
                f"{ASSOC_BASE}/{from_object_type}/{to_object_type}/labels",
            )

        if action == "batch_read":
            if not inputs:
                return {"error": "inputs is required for 'batch_read'"}
            return await client.post(  # type: ignore[return-value]
                f"{ASSOC_BASE}/{from_object_type}/{to_object_type}/batch/read",
                json={"inputs": inputs},
            )

        if action == "batch_create":
            if not inputs:
                return {"error": "inputs is required for 'batch_create'"}
            # If any input has "types", use labelled batch create;
            # otherwise use default batch associate.
            has_types = any("types" in inp for inp in inputs)
            if has_types:
                path = f"{ASSOC_BASE}/{from_object_type}/{to_object_type}/batch/create"
            else:
                path = f"{ASSOC_BASE}/{from_object_type}/{to_object_type}/batch/associate/default"
            return await client.post(path, json={"inputs": inputs})  # type: ignore[return-value]

        # batch_delete
        if not inputs:
            return {"error": "inputs is required for 'batch_delete'"}
        result = await client.post(
            f"{ASSOC_BASE}/{from_object_type}/{to_object_type}/batch/archive",
            json={"inputs": inputs},
        )
        return result if result is not None else {"status": "deleted"}  # type: ignore[return-value]

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
