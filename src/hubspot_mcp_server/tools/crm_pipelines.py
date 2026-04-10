"""CRM Pipelines and Pipeline Stages tools for the HubSpot MCP Server.

Provides tools for managing sales/service pipelines and their stages
(deal stages, ticket statuses, etc.).
"""

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

BASE = "/crm/pipelines/2026-03"


# ---------------------------------------------------------------------------
# Pipelines CRUD
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_pipelines_list(
    objectType: str,
) -> dict[str, Any]:
    """List all pipelines for a CRM object type.

    Returns every pipeline and its stages for the specified object type.

    Args:
        objectType: The CRM object type that uses pipelines.  Valid types:
            deals, tickets, appointments, courses, listings, orders,
            services, leads.
    """
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_get(
    objectType: str,
    pipelineId: str,
) -> dict[str, Any]:
    """Get a single pipeline by ID.

    Returns the pipeline details including all stages.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
    """
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}/{pipelineId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_create(
    objectType: str,
    label: str,
    displayOrder: int,
    stages: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create a new pipeline for a CRM object type.

    Each stage dict should include:
    - ``label``: Human-readable stage name.
    - ``displayOrder``: Position of the stage within the pipeline.
    - ``metadata``: Stage metadata dict.

    For deal pipelines, stage metadata must include ``probability`` (a float
    from 0.0 to 1.0 representing the win likelihood at that stage).  For
    ticket pipelines, stage metadata can include ``ticketState`` ("OPEN" or
    "CLOSED").

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        label: Human-readable pipeline name.
        displayOrder: Position of the pipeline in the UI.
        stages: List of stage definition dicts.
    """
    body: dict[str, Any] = {
        "label": label,
        "displayOrder": displayOrder,
        "stages": stages,
    }
    try:
        client = get_client()
        return await client.post(f"{BASE}/{objectType}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_update(
    objectType: str,
    pipelineId: str,
    label: str | None = None,
    displayOrder: int | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """Update an existing pipeline (partial update).

    Only the fields provided will be changed; omitted fields keep their
    current values.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline to update.
        label: New pipeline name.
        displayOrder: New display position.
        archived: Set to True to archive the pipeline.
    """
    body: dict[str, Any] = {}
    if label is not None:
        body["label"] = label
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    if archived is not None:
        body["archived"] = archived
    try:
        client = get_client()
        return await client.patch(
            f"{BASE}/{objectType}/{pipelineId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_replace(
    objectType: str,
    pipelineId: str,
    label: str,
    displayOrder: int,
    stages: list[dict[str, Any]],
) -> dict[str, Any]:
    """Fully replace a pipeline definition.

    This replaces the entire pipeline including its stages.  Any stages not
    included in the new ``stages`` list will be removed.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline to replace.
        label: Pipeline name.
        displayOrder: Display position.
        stages: Complete list of stage definition dicts.
    """
    body: dict[str, Any] = {
        "label": label,
        "displayOrder": displayOrder,
        "stages": stages,
    }
    try:
        client = get_client()
        return await client.put(
            f"{BASE}/{objectType}/{pipelineId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_delete(
    objectType: str,
    pipelineId: str,
    validateReferencesBeforeDelete: bool | None = None,
) -> dict[str, Any]:
    """Delete a pipeline.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline to delete.
        validateReferencesBeforeDelete: If True, the API will check for
            objects still using this pipeline and return an error instead
            of deleting if references exist.
    """
    params: dict[str, Any] = {}
    if validateReferencesBeforeDelete is not None:
        params["validateReferencesBeforeDelete"] = validateReferencesBeforeDelete
    try:
        client = get_client()
        result = await client.delete(
            f"{BASE}/{objectType}/{pipelineId}", params=params or None
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipelines_audit(
    objectType: str,
    pipelineId: str,
) -> dict[str, Any]:
    """Get the audit log for a pipeline.

    Returns a chronological list of changes made to the pipeline (creation,
    label changes, stage additions/removals, etc.).

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
    """
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}/{pipelineId}/audit")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Pipeline Stages CRUD
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_pipeline_stages_list(
    objectType: str,
    pipelineId: str,
) -> dict[str, Any]:
    """List all stages in a pipeline.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
    """
    try:
        client = get_client()
        return await client.get(
            f"{BASE}/{objectType}/{pipelineId}/stages"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_get(
    objectType: str,
    pipelineId: str,
    stageId: str,
) -> dict[str, Any]:
    """Get a single pipeline stage by ID.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
        stageId: The ID of the stage.
    """
    try:
        client = get_client()
        return await client.get(
            f"{BASE}/{objectType}/{pipelineId}/stages/{stageId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_create(
    objectType: str,
    pipelineId: str,
    label: str,
    displayOrder: int,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a new stage in a pipeline.

    For deal pipelines, metadata should include ``probability`` (0.0–1.0).
    For ticket pipelines, metadata can include ``ticketState`` ("OPEN" or
    "CLOSED").

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline to add the stage to.
        label: Human-readable stage name.
        displayOrder: Position of the stage within the pipeline.
        metadata: Stage metadata dict (e.g. {"probability": "0.5"}).
    """
    body: dict[str, Any] = {
        "label": label,
        "displayOrder": displayOrder,
    }
    if metadata is not None:
        body["metadata"] = metadata
    try:
        client = get_client()
        return await client.post(
            f"{BASE}/{objectType}/{pipelineId}/stages", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_update(
    objectType: str,
    pipelineId: str,
    stageId: str,
    label: str | None = None,
    displayOrder: int | None = None,
    metadata: dict[str, Any] | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """Update an existing pipeline stage (partial update).

    Only the fields provided will be changed.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
        stageId: The ID of the stage to update.
        label: New stage name.
        displayOrder: New position within the pipeline.
        metadata: Updated stage metadata.
        archived: Set to True to archive the stage.
    """
    body: dict[str, Any] = {}
    if label is not None:
        body["label"] = label
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    if metadata is not None:
        body["metadata"] = metadata
    if archived is not None:
        body["archived"] = archived
    try:
        client = get_client()
        return await client.patch(
            f"{BASE}/{objectType}/{pipelineId}/stages/{stageId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_replace(
    objectType: str,
    pipelineId: str,
    stageId: str,
    label: str,
    displayOrder: int,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Fully replace a pipeline stage definition.

    Unlike the update endpoint, this replaces the entire stage definition.
    All required fields must be provided.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
        stageId: The ID of the stage to replace.
        label: Stage name.
        displayOrder: Position within the pipeline.
        metadata: Stage metadata (e.g. {"probability": "0.75"}).
    """
    body: dict[str, Any] = {
        "label": label,
        "displayOrder": displayOrder,
    }
    if metadata is not None:
        body["metadata"] = metadata
    try:
        client = get_client()
        return await client.put(
            f"{BASE}/{objectType}/{pipelineId}/stages/{stageId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_delete(
    objectType: str,
    pipelineId: str,
    stageId: str,
) -> dict[str, Any]:
    """Delete a pipeline stage.

    Objects currently in this stage should be moved to another stage first.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
        stageId: The ID of the stage to delete.
    """
    try:
        client = get_client()
        result = await client.delete(
            f"{BASE}/{objectType}/{pipelineId}/stages/{stageId}"
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_pipeline_stages_audit(
    objectType: str,
    pipelineId: str,
    stageId: str,
) -> dict[str, Any]:
    """Get the audit log for a specific pipeline stage.

    Returns a chronological list of changes made to the stage.

    Args:
        objectType: The CRM object type (e.g. "deals", "tickets").
        pipelineId: The ID of the pipeline.
        stageId: The ID of the stage.
    """
    try:
        client = get_client()
        return await client.get(
            f"{BASE}/{objectType}/{pipelineId}/stages/{stageId}/audit"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
