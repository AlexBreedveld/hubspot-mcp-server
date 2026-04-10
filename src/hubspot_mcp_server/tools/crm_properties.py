"""CRM Properties and Property Groups tools for the HubSpot MCP Server.

Provides tools for managing object properties, property groups, and property
validation rules across all CRM object types.
"""

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

BASE = "/crm/properties/2026-03"
VALIDATIONS_BASE = "/crm/property-validations/2026-03"


# ---------------------------------------------------------------------------
# Properties CRUD
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_properties_list(
    objectType: str,
    archived: bool | None = None,
    dataSensitivity: str | None = None,
) -> dict[str, Any]:
    """List all properties for a CRM object type.

    Returns every property definition (name, label, type, field type, group,
    options, etc.) for the specified object type.

    Args:
        objectType: The CRM object type.  Standard types include contacts,
            companies, deals, tickets, products, line_items, quotes, etc.
            Custom objects use their internal name.
        archived: If True, return only archived properties.
        dataSensitivity: Filter by data-sensitivity level (e.g. "sensitive").
    """
    params: dict[str, Any] = {}
    if archived is not None:
        params["archived"] = archived
    if dataSensitivity is not None:
        params["dataSensitivity"] = dataSensitivity
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}", params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_get(
    objectType: str,
    propertyName: str,
) -> dict[str, Any]:
    """Get a single property definition by name.

    Returns the full property definition including type, field type, options,
    group, description, and more.

    Args:
        objectType: The CRM object type (e.g. "contacts", "deals").
        propertyName: The internal name of the property.
    """
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}/{propertyName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_create(
    objectType: str,
    name: str,
    label: str,
    type: str,
    fieldType: str,
    groupName: str,
    description: str | None = None,
    options: list[dict[str, Any]] | None = None,
    displayOrder: int | None = None,
    hasUniqueValue: bool | None = None,
    hidden: bool | None = None,
) -> dict[str, Any]:
    """Create a new property on a CRM object type.

    Both ``type`` and ``fieldType`` are required.  Valid type values:
    bool, enumeration, date, datetime, string, number.  Valid fieldType values:
    text, textarea, select, radio, checkbox, booleancheckbox, number, date,
    phonenumber, html, calculation_equation.

    When type is "enumeration" the ``options`` list is required. Each option
    dict should contain ``label``, ``value``, and optionally ``displayOrder``.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        name: Internal property name (lowercase, no spaces – use underscores).
        label: Human-readable label shown in the HubSpot UI.
        type: Data type – one of bool, enumeration, date, datetime, string,
            number.
        fieldType: UI widget type – one of text, textarea, select, radio,
            checkbox, booleancheckbox, number, date, phonenumber, html,
            calculation_equation.
        groupName: Property group to place this property in.
        description: Optional description of the property.
        options: Required for enumeration type.  List of dicts each with
            ``label``, ``value``, and optional ``displayOrder``.
        displayOrder: Position of the property in the UI.
        hasUniqueValue: If True, HubSpot enforces uniqueness of this value.
        hidden: If True, the property is hidden in the HubSpot UI.
    """
    body: dict[str, Any] = {
        "name": name,
        "label": label,
        "type": type,
        "fieldType": fieldType,
        "groupName": groupName,
    }
    if description is not None:
        body["description"] = description
    if options is not None:
        body["options"] = options
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    if hasUniqueValue is not None:
        body["hasUniqueValue"] = hasUniqueValue
    if hidden is not None:
        body["hidden"] = hidden
    try:
        client = get_client()
        return await client.post(f"{BASE}/{objectType}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_update(
    objectType: str,
    propertyName: str,
    label: str | None = None,
    description: str | None = None,
    displayOrder: int | None = None,
    hidden: bool | None = None,
    options: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Update an existing property on a CRM object type.

    Only the fields provided will be updated; omitted fields keep their
    current values.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        propertyName: The internal name of the property to update.
        label: New human-readable label.
        description: New description.
        displayOrder: New display position in the UI.
        hidden: Whether the property should be hidden.
        options: Updated options list (for enumeration properties).
    """
    body: dict[str, Any] = {}
    if label is not None:
        body["label"] = label
    if description is not None:
        body["description"] = description
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    if hidden is not None:
        body["hidden"] = hidden
    if options is not None:
        body["options"] = options
    try:
        client = get_client()
        return await client.patch(f"{BASE}/{objectType}/{propertyName}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_delete(
    objectType: str,
    propertyName: str,
) -> dict[str, Any]:
    """Delete (archive) a property from a CRM object type.

    This archives the property; it can no longer be used in forms, views, or
    filters.  Existing data stored in the property is preserved but hidden.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        propertyName: The internal name of the property to delete.
    """
    try:
        client = get_client()
        result = await client.delete(f"{BASE}/{objectType}/{propertyName}")
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Properties Batch Operations
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_properties_batch_create(
    objectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create multiple properties in a single batch request.

    Each element in ``inputs`` is a full property-creation object (same
    fields as hubspot_properties_create: name, label, type, fieldType,
    groupName, etc.).

    Args:
        objectType: The CRM object type (e.g. "contacts").
        inputs: List of property-creation objects.
    """
    try:
        client = get_client()
        return await client.post(
            f"{BASE}/{objectType}/batch/create", json={"inputs": inputs}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_batch_read(
    objectType: str,
    inputs: list[dict[str, Any]],
    archived: bool | None = None,
) -> dict[str, Any]:
    """Read multiple properties by name in a single batch request.

    Each element in ``inputs`` must contain a ``name`` key identifying the
    property to retrieve.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        inputs: List of dicts each with a ``name`` key (the property name).
        archived: If True, include archived properties in the response.
    """
    body: dict[str, Any] = {"inputs": inputs}
    if archived is not None:
        body["archived"] = archived
    try:
        client = get_client()
        return await client.post(f"{BASE}/{objectType}/batch/read", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_properties_batch_archive(
    objectType: str,
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Archive (delete) multiple properties in a single batch request.

    Each element in ``inputs`` must contain a ``name`` key identifying the
    property to archive.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        inputs: List of dicts each with a ``name`` key (the property name).
    """
    try:
        client = get_client()
        result = await client.post(
            f"{BASE}/{objectType}/batch/archive", json={"inputs": inputs}
        )
        return result if result is not None else {"status": "archived"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Property Groups
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_property_groups_list(
    objectType: str,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List all property groups for a CRM object type.

    Property groups are used to organise properties into logical sections in
    the HubSpot UI (e.g. "Contact information", "Social Media").

    Args:
        objectType: The CRM object type (e.g. "contacts").
        archived: If True, return only archived groups.
    """
    params: dict[str, Any] = {}
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(
            f"{BASE}/{objectType}/groups", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_property_groups_get(
    objectType: str,
    groupName: str,
) -> dict[str, Any]:
    """Get a single property group by name.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        groupName: The internal name of the property group.
    """
    try:
        client = get_client()
        return await client.get(f"{BASE}/{objectType}/groups/{groupName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_property_groups_create(
    objectType: str,
    name: str,
    label: str,
    displayOrder: int | None = None,
) -> dict[str, Any]:
    """Create a new property group on a CRM object type.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        name: Internal group name (lowercase, underscores).
        label: Human-readable group label shown in the UI.
        displayOrder: Position of the group among other groups.
    """
    body: dict[str, Any] = {"name": name, "label": label}
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    try:
        client = get_client()
        return await client.post(f"{BASE}/{objectType}/groups", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_property_groups_update(
    objectType: str,
    groupName: str,
    label: str | None = None,
    displayOrder: int | None = None,
) -> dict[str, Any]:
    """Update an existing property group.

    Only the fields provided will be updated.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        groupName: The internal name of the group to update.
        label: New human-readable label.
        displayOrder: New display position.
    """
    body: dict[str, Any] = {}
    if label is not None:
        body["label"] = label
    if displayOrder is not None:
        body["displayOrder"] = displayOrder
    try:
        client = get_client()
        return await client.patch(
            f"{BASE}/{objectType}/groups/{groupName}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_property_groups_delete(
    objectType: str,
    groupName: str,
) -> dict[str, Any]:
    """Delete (archive) a property group from a CRM object type.

    All properties within the group remain but become ungrouped.

    Args:
        objectType: The CRM object type (e.g. "contacts").
        groupName: The internal name of the group to delete.
    """
    try:
        client = get_client()
        result = await client.delete(f"{BASE}/{objectType}/groups/{groupName}")
        return result if result is not None else {"status": "deleted"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Property Validations
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_property_validations_list(
    objectTypeId: str,
) -> dict[str, Any]:
    """List property validation rules for an object type.

    Validation rules enforce constraints on property values (e.g. min/max
    length, regex patterns).

    Common objectTypeIds:
        "0-1" — contacts
        "0-2" — companies
        "0-3" — deals
        "0-5" — tickets

    Custom object type IDs can be found via the CRM schemas/object-types API.

    Args:
        objectTypeId: The internal HubSpot object type ID (e.g. "0-1").
    """
    try:
        client = get_client()
        return await client.get(f"{VALIDATIONS_BASE}/{objectTypeId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_property_validations_update(
    objectTypeId: str,
    propertyName: str,
    ruleType: str,
    ruleArguments: list[str] | None = None,
    shouldApplyNormalization: bool | None = None,
) -> dict[str, Any]:
    """Create or update a validation rule for a specific property.

    Args:
        objectTypeId: The internal HubSpot object type ID (e.g. "0-1").
        propertyName: The internal property name to apply the rule to.
        ruleType: The type of validation rule (e.g. "min_length",
            "max_length", "regex").
        ruleArguments: Arguments for the rule (e.g. ["5"] for min_length).
        shouldApplyNormalization: If True, normalise values before validation.
    """
    body: dict[str, Any] = {}
    if ruleArguments is not None:
        body["ruleArguments"] = ruleArguments
    if shouldApplyNormalization is not None:
        body["shouldApplyNormalization"] = shouldApplyNormalization
    try:
        client = get_client()
        return await client.put(
            f"{VALIDATIONS_BASE}/{objectTypeId}/{propertyName}/rule-type/{ruleType}",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
