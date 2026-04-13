"""Proxy tool consolidating all CRM pipeline and pipeline-stage operations.

Replaces 14 individual tools with a single parameterised ``hubspot_crm_pipelines``
MCP tool to reduce context-window usage.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_BASE = "/crm/pipelines/2026-03"

_VALID_ACTIONS = frozenset({
    "list", "get", "create", "update", "replace", "delete",
    "list_stages", "get_stage", "create_stage", "update_stage",
    "replace_stage", "delete_stage",
    "list_audit", "list_stage_audit",
})


@mcp.tool()
async def hubspot_crm_pipelines(
    action: str,
    object_type: str,
    pipeline_id: str | None = None,
    stage_id: str | None = None,
    body: dict | None = None,
) -> dict[str, Any]:
    """Manage CRM pipelines and pipeline stages (deals, tickets, etc.).

    Pipeline actions:
      list       – List all pipelines for object_type.
      get        – Get one pipeline. Requires: pipeline_id.
      create     – Create pipeline. Requires: body {label, displayOrder, stages}.
      update     – Partial update. Requires: pipeline_id, body {label?, displayOrder?, archived?}.
      replace    – Full replace. Requires: pipeline_id, body {label, displayOrder, stages}.
      delete     – Delete pipeline. Requires: pipeline_id.
      list_audit – Audit log for a pipeline. Requires: pipeline_id.

    Stage actions:
      list_stages      – List stages. Requires: pipeline_id.
      get_stage        – Get one stage. Requires: pipeline_id, stage_id.
      create_stage     – Create stage. Requires: pipeline_id, body {label, displayOrder, metadata?}.
      update_stage     – Partial update. Requires: pipeline_id, stage_id, body.
      replace_stage    – Full replace. Requires: pipeline_id, stage_id, body {label, displayOrder, metadata?}.
      delete_stage     – Delete stage. Requires: pipeline_id, stage_id.
      list_stage_audit – Audit log for a stage. Requires: pipeline_id, stage_id.

    Args:
        action: Operation to perform (see above).
        object_type: CRM type that uses pipelines (deals, tickets, etc.).
        pipeline_id: Pipeline ID (required for most actions).
        stage_id: Stage ID (required for stage-specific actions).
        body: Request body for create/update/replace actions.
    """
    if action not in _VALID_ACTIONS:
        return {"error": f"Invalid action '{action}'. Must be one of: {sorted(_VALID_ACTIONS)}"}

    client = get_client()
    try:
        # -- Pipelines ------------------------------------------------------
        if action == "list":
            return await client.get(f"{_BASE}/{object_type}")

        if action == "get":
            if not pipeline_id:
                return {"error": "pipeline_id is required for get"}
            return await client.get(f"{_BASE}/{object_type}/{pipeline_id}")

        if action == "create":
            if not body:
                return {"error": "body is required for create (must contain label, displayOrder, stages)"}
            return await client.post(f"{_BASE}/{object_type}", json=body)

        if action == "update":
            if not pipeline_id:
                return {"error": "pipeline_id is required for update"}
            return await client.patch(
                f"{_BASE}/{object_type}/{pipeline_id}", json=body or {},
            )

        if action == "replace":
            if not pipeline_id:
                return {"error": "pipeline_id is required for replace"}
            if not body:
                return {"error": "body is required for replace (must contain label, displayOrder, stages)"}
            return await client.put(
                f"{_BASE}/{object_type}/{pipeline_id}", json=body,
            )

        if action == "delete":
            if not pipeline_id:
                return {"error": "pipeline_id is required for delete"}
            result = await client.delete(f"{_BASE}/{object_type}/{pipeline_id}")
            return result if result is not None else {"status": "deleted"}

        if action == "list_audit":
            if not pipeline_id:
                return {"error": "pipeline_id is required for list_audit"}
            return await client.get(
                f"{_BASE}/{object_type}/{pipeline_id}/audit",
            )

        # -- Stages ---------------------------------------------------------
        if not pipeline_id:
            return {"error": f"pipeline_id is required for {action}"}

        stages_url = f"{_BASE}/{object_type}/{pipeline_id}/stages"

        if action == "list_stages":
            return await client.get(stages_url)

        if action == "get_stage":
            if not stage_id:
                return {"error": "stage_id is required for get_stage"}
            return await client.get(f"{stages_url}/{stage_id}")

        if action == "create_stage":
            if not body:
                return {"error": "body is required for create_stage (must contain label, displayOrder)"}
            return await client.post(stages_url, json=body)

        if action == "update_stage":
            if not stage_id:
                return {"error": "stage_id is required for update_stage"}
            return await client.patch(
                f"{stages_url}/{stage_id}", json=body or {},
            )

        if action == "replace_stage":
            if not stage_id:
                return {"error": "stage_id is required for replace_stage"}
            if not body:
                return {"error": "body is required for replace_stage (must contain label, displayOrder)"}
            return await client.put(f"{stages_url}/{stage_id}", json=body)

        if action == "delete_stage":
            if not stage_id:
                return {"error": "stage_id is required for delete_stage"}
            result = await client.delete(f"{stages_url}/{stage_id}")
            return result if result is not None else {"status": "deleted"}

        if action == "list_stage_audit":
            if not stage_id:
                return {"error": "stage_id is required for list_stage_audit"}
            return await client.get(f"{stages_url}/{stage_id}/audit")

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}

    return {"error": f"Unhandled action '{action}'"}
