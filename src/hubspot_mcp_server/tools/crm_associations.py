"""CRM Associations tools for the HubSpot MCP Server.

Provides tools for managing associations between CRM objects, including
creating/deleting associations, managing association labels, and configuring
association limits.
"""

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

OBJECTS_BASE = "/crm/objects/2026-03"
ASSOC_BASE = "/crm/associations/2026-03"


# ---------------------------------------------------------------------------
# Single-object Association Operations
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_associations_list(
    objectType: str,
    objectId: str,
    toObjectType: str,
    after: str | None = None,
    limit: int | None = None,
) -> dict[str, Any]:
    """List all associations from a specific object to another object type.

    Returns the association details (target object IDs and association types)
    for a given source object.

    Args:
        objectType: The source object type (e.g. "contacts", "deals").
        objectId: The ID of the source object.
        toObjectType: The target object type to list associations to.
        after: Pagination cursor for the next page of results.
        limit: Maximum number of associations to return per page.
    """
    params: dict[str, Any] = {}
    if after is not None:
        params["after"] = after
    if limit is not None:
        params["limit"] = limit
    try:
        client = get_client()
        return await client.get(
            f"{OBJECTS_BASE}/{objectType}/{objectId}/associations/{toObjectType}",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_create(
    objectType: str,
    objectId: str,
    toObjectType: str,
    toObjectId: str,
    associationCategory: str,
    associationTypeId: int,
) -> dict[str, Any]:
    """Create a labelled association between two CRM objects.

    Use this when you need to specify a particular association type (label).
    For simple default associations, use hubspot_associations_create_default.

    Args:
        objectType: The source object type (e.g. "contacts").
        objectId: The ID of the source object.
        toObjectType: The target object type (e.g. "companies").
        toObjectId: The ID of the target object.
        associationCategory: The category — either "HUBSPOT_DEFINED" for
            built-in types or "USER_DEFINED" for custom labels.
        associationTypeId: The numeric association type ID.  Use
            hubspot_association_labels_list to discover available type IDs.
    """
    body = [
        {
            "associationCategory": associationCategory,
            "associationTypeId": associationTypeId,
        }
    ]
    try:
        client = get_client()
        return await client.put(
            f"{OBJECTS_BASE}/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId}",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_create_default(
    fromObjectType: str,
    fromObjectId: str,
    toObjectType: str,
    toObjectId: str,
) -> dict[str, Any]:
    """Create the default (unlabeled) association between two CRM objects.

    This is the simplest way to associate two records.  It uses HubSpot's
    default association type for the given object type pair.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        fromObjectId: The ID of the source object.
        toObjectType: The target object type (e.g. "companies").
        toObjectId: The ID of the target object.
    """
    try:
        client = get_client()
        return await client.put(
            f"{OBJECTS_BASE}/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId}",
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_delete(
    objectType: str,
    objectId: str,
    toObjectType: str,
    toObjectId: str,
) -> dict[str, Any]:
    """Delete all associations between two specific CRM objects.

    WARNING: Deleting the default unlabeled association type removes ALL
    associations between these two records, including any labelled
    associations.

    Args:
        objectType: The source object type (e.g. "contacts").
        objectId: The ID of the source object.
        toObjectType: The target object type (e.g. "companies").
        toObjectId: The ID of the target object.
    """
    try:
        client = get_client()
        result = await client.delete(
            f"{OBJECTS_BASE}/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId}",
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Batch Association Operations
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_associations_batch_read(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Read associations for multiple source objects in a single request.

    Each element in ``inputs`` must contain an ``id`` key with the source
    object ID.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of dicts each with an ``id`` key (the source object ID).
    """
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/batch/read",
            json={"inputs": inputs},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_batch_create(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create associations for multiple object pairs in a single request.

    Each element in ``inputs`` should contain:
    - ``from``: dict with ``id`` key (source object ID)
    - ``to``: dict with ``id`` key (target object ID)
    - ``types``: list of dicts each with ``associationCategory`` and
      ``associationTypeId``

    Maximum 2000 inputs per request.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of association-creation objects.
    """
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/batch/create",
            json={"inputs": inputs},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_batch_create_default(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create default (unlabeled) associations for multiple object pairs.

    Each element in ``inputs`` should contain:
    - ``from``: dict with ``id`` key (source object ID)
    - ``to``: dict with ``id`` key (target object ID)

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of dicts each with ``from`` and ``to`` objects
            containing ``id`` keys.
    """
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/batch/associate/default",
            json={"inputs": inputs},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_batch_delete(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Delete (archive) associations for multiple object pairs.

    Each element in ``inputs`` should contain ``from`` and ``to`` dicts
    identifying the object pair.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of association objects to delete.
    """
    try:
        client = get_client()
        result = await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/batch/archive",
            json={"inputs": inputs},
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_associations_batch_delete_labels(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Remove specific association labels from multiple object pairs.

    Unlike hubspot_associations_batch_delete which removes the entire
    association, this only removes specific labels while keeping the
    underlying association intact.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of association label objects to remove.
    """
    try:
        client = get_client()
        result = await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/batch/labels/archive",
            json={"inputs": inputs},
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Association Labels (Definitions)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_association_labels_list(
    fromObjectType: str,
    toObjectType: str,
) -> dict[str, Any]:
    """List all association labels (types) between two object types.

    Returns the built-in and custom association types with their IDs,
    labels, and categories.  Use the returned ``typeId`` values when
    creating labelled associations.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
    """
    try:
        client = get_client()
        return await client.get(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/labels",
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_labels_create(
    fromObjectType: str,
    toObjectType: str,
    label: str,
    inverseLabel: str,
    name: str,
) -> dict[str, Any]:
    """Create a new custom association label between two object types.

    Custom labels let you describe the relationship between objects (e.g.
    "Primary Contact" ↔ "Primary Company").

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        label: The label shown on the "from" side (e.g. "Primary Company").
        inverseLabel: The label shown on the "to" side (e.g. "Primary Contact").
        name: Internal name for the association label.
    """
    body = {
        "label": label,
        "inverseLabel": inverseLabel,
        "name": name,
    }
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/labels",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_labels_update(
    fromObjectType: str,
    toObjectType: str,
    associationTypeId: int,
    label: str,
    inverseLabel: str,
) -> dict[str, Any]:
    """Update an existing association label.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        associationTypeId: The numeric type ID of the label to update.
        label: New label for the "from" side.
        inverseLabel: New label for the "to" side.
    """
    body = {
        "associationTypeId": associationTypeId,
        "label": label,
        "inverseLabel": inverseLabel,
    }
    try:
        client = get_client()
        return await client.put(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/labels",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_labels_delete(
    fromObjectType: str,
    toObjectType: str,
    associationTypeId: int,
) -> dict[str, Any]:
    """Delete a custom association label.

    Only custom (USER_DEFINED) labels can be deleted.  Built-in HubSpot
    association types cannot be removed.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        associationTypeId: The numeric type ID of the label to delete.
    """
    try:
        client = get_client()
        result = await client.delete(
            f"{ASSOC_BASE}/{fromObjectType}/{toObjectType}/labels/{associationTypeId}",
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Association Limits (Configuration)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_association_limits_list() -> dict[str, Any]:
    """List all association limit configurations across all object types.

    Returns the maximum number of associations allowed for each object type
    pair and association type.
    """
    try:
        client = get_client()
        return await client.get(
            f"{ASSOC_BASE}/definitions/configurations/all",
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_limits_get(
    fromObjectType: str,
    toObjectType: str,
) -> dict[str, Any]:
    """Get association limit configurations for a specific object type pair.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
    """
    try:
        client = get_client()
        return await client.get(
            f"{ASSOC_BASE}/definitions/configurations/{fromObjectType}/{toObjectType}",
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_limits_create(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create association limit configurations for an object type pair.

    Each element in ``inputs`` should contain:
    - ``category``: The association category (e.g. "HUBSPOT_DEFINED").
    - ``typeId``: The association type ID.
    - ``maxToObjectIds``: The maximum number of associations allowed.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of limit configuration objects.
    """
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/definitions/configurations/{fromObjectType}/{toObjectType}/batch/create",
            json={"inputs": inputs},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_limits_update(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Update association limit configurations for an object type pair.

    Each element in ``inputs`` should contain the updated limit
    configuration fields (category, typeId, maxToObjectIds).

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of updated limit configuration objects.
    """
    try:
        client = get_client()
        return await client.post(
            f"{ASSOC_BASE}/definitions/configurations/{fromObjectType}/{toObjectType}/batch/update",
            json={"inputs": inputs},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_association_limits_delete(
    fromObjectType: str,
    toObjectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Delete association limit configurations for an object type pair.

    Args:
        fromObjectType: The source object type (e.g. "contacts").
        toObjectType: The target object type (e.g. "companies").
        inputs: List of limit configuration identifiers to delete.
    """
    try:
        client = get_client()
        result = await client.post(
            f"{ASSOC_BASE}/definitions/configurations/{fromObjectType}/{toObjectType}/batch/purge",
            json={"inputs": inputs},
        )
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
