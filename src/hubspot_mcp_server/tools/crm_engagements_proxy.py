"""Proxy tool consolidating all CRM engagement operations into one MCP tool."""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_VALID_TYPES = frozenset({
    "calls", "emails", "meetings", "notes", "tasks",
    "postal_mail", "communications", "goal_targets",
})

_VALID_ACTIONS = frozenset({
    "list", "get", "create", "update", "delete", "search",
    "batch_create", "batch_read", "batch_update", "batch_archive", "batch_upsert",
})


@mcp.tool()
async def hubspot_crm_engagements(
    action: str,
    engagement_type: str,
    engagement_id: str | None = None,
    properties: dict | None = None,
    properties_list: list[str] | None = None,
    query: str | None = None,
    filter_groups: list[dict] | None = None,
    sorts: list[dict] | None = None,
    limit: int = 10,
    after: str | None = None,
    inputs: list[dict] | None = None,
    id_property: str | None = None,
) -> dict:
    """Manage HubSpot CRM engagements. Replaces per-type tools with one parameterized tool.

    Engagement types: calls, emails, meetings, notes, tasks, postal_mail,
    communications, goal_targets.

    Actions & required params:
      list          — limit, after, properties_list
      get           — engagement_id*, properties_list
      create        — properties* (dict of field->value)
      update        — engagement_id*, properties*
      delete        — engagement_id*
      search        — filter_groups* (list of {filters:[{propertyName,operator,value}]}),
                      sorts, properties_list, limit, after
      batch_create  — inputs* (list of {properties:{...}})
      batch_read    — inputs* (list of {id:"..."}), properties_list, id_property
      batch_update  — inputs* (list of {id, properties})
      batch_archive — inputs* (list of {id:"..."})
      batch_upsert  — inputs* (list of {properties, id/idProperty})

    (* = required for that action)

    Examples:
      List calls:    action="list", engagement_type="calls", limit=5
      Get note:      action="get", engagement_type="notes", engagement_id="123"
      Search emails: action="search", engagement_type="emails",
        filter_groups=[{"filters":[{"propertyName":"hs_email_subject",
        "operator":"CONTAINS_TOKEN","value":"invoice"}]}]
    """
    if engagement_type not in _VALID_TYPES:
        return {
            "error": f"Invalid engagement_type '{engagement_type}'. "
            f"Must be one of: {', '.join(sorted(_VALID_TYPES))}"
        }
    if action not in _VALID_ACTIONS:
        return {
            "error": f"Invalid action '{action}'. "
            f"Must be one of: {', '.join(sorted(_VALID_ACTIONS))}"
        }

    base = f"/crm/v3/objects/{engagement_type}"
    client = get_client()

    try:
        if action == "list":
            params: dict[str, Any] = {"limit": limit}
            if after:
                params["after"] = after
            if properties_list:
                params["properties"] = ",".join(properties_list)
            return await client.get(base, params=params)  # type: ignore[return-value]

        if action == "get":
            if not engagement_id:
                return {"error": "engagement_id is required for 'get'"}
            params = {}
            if properties_list:
                params["properties"] = ",".join(properties_list)
            return await client.get(  # type: ignore[return-value]
                f"{base}/{engagement_id}", params=params or None
            )

        if action == "create":
            if not properties:
                return {"error": "properties dict is required for 'create'"}
            return await client.post(base, json={"properties": properties})  # type: ignore[return-value]

        if action == "update":
            if not engagement_id:
                return {"error": "engagement_id is required for 'update'"}
            if not properties:
                return {"error": "properties dict is required for 'update'"}
            return await client.patch(  # type: ignore[return-value]
                f"{base}/{engagement_id}", json={"properties": properties}
            )

        if action == "delete":
            if not engagement_id:
                return {"error": "engagement_id is required for 'delete'"}
            result = await client.delete(f"{base}/{engagement_id}")
            return result or {"status": "deleted"}  # type: ignore[return-value]

        if action == "search":
            if not filter_groups:
                return {"error": "filter_groups is required for 'search'"}
            body: dict[str, Any] = {"filterGroups": filter_groups, "limit": limit}
            if sorts:
                body["sorts"] = sorts
            if properties_list:
                body["properties"] = properties_list
            if after:
                body["after"] = after
            if query:
                body["query"] = query
            return await client.post(f"{base}/search", json=body)  # type: ignore[return-value]

        if action == "batch_create":
            if not inputs:
                return {"error": "inputs is required for 'batch_create'"}
            return await client.post(  # type: ignore[return-value]
                f"{base}/batch/create", json={"inputs": inputs}
            )

        if action == "batch_read":
            if not inputs:
                return {"error": "inputs is required for 'batch_read'"}
            body = {"inputs": inputs}
            if properties_list:
                body["properties"] = properties_list  # type: ignore[assignment]
            if id_property:
                body["idProperty"] = id_property  # type: ignore[assignment]
            return await client.post(f"{base}/batch/read", json=body)  # type: ignore[return-value]

        if action == "batch_update":
            if not inputs:
                return {"error": "inputs is required for 'batch_update'"}
            return await client.post(  # type: ignore[return-value]
                f"{base}/batch/update", json={"inputs": inputs}
            )

        if action == "batch_archive":
            if not inputs:
                return {"error": "inputs is required for 'batch_archive'"}
            result = await client.post(
                f"{base}/batch/archive", json={"inputs": inputs}
            )
            return result or {"status": "archived"}  # type: ignore[return-value]

        # batch_upsert
        if not inputs:
            return {"error": "inputs is required for 'batch_upsert'"}
        return await client.post(  # type: ignore[return-value]
            f"{base}/batch/upsert", json={"inputs": inputs}
        )

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
