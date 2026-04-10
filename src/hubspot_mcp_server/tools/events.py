"""Events tools — Analytics, Custom Events, Event Definitions, Event Properties.

Registers MCP tools for:
- Event Occurrences (web analytics) — Enterprise only
- Custom Event Send (behavioral event completions)
- Custom Event Definitions CRUD
- Custom Event Properties CRUD
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# Event Occurrences (web analytics) — /events/event-occurrences/2026-03
# ---------------------------------------------------------------------------
_OCCURRENCES = "/events/event-occurrences/2026-03"


@mcp.tool()
async def hubspot_event_occurrences_list(
    eventType: str | None = None,
    objectType: str | None = None,
    objectId: str | None = None,
    after: str | None = None,
    before: str | None = None,
    limit: int | None = None,
) -> dict:
    """Retrieve event occurrences (web analytics events).

    Requires scope: oauth-access. Enterprise only.

    Args:
        eventType: Filter by event type name, optional
        objectType: Filter by CRM object type (e.g. contact, company), optional
        objectId: Filter by CRM object ID, optional
        after: Pagination cursor (forward), optional
        before: Pagination cursor (backward), optional
        limit: Max results to return, optional

    Returns:
        dict with 'results' list of event occurrences and optional 'paging'
    """
    client = get_client()
    params: dict = {}
    if eventType:
        params["eventType"] = eventType
    if objectType:
        params["objectType"] = objectType
    if objectId:
        params["objectId"] = objectId
    if after:
        params["after"] = after
    if before:
        params["before"] = before
    if limit is not None:
        params["limit"] = limit
    try:
        return await client.get(_OCCURRENCES, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_types_list() -> dict:
    """Retrieve available event type names.

    Returns:
        dict with 'eventTypes' list of available event type strings
    """
    client = get_client()
    try:
        return await client.get(f"{_OCCURRENCES}/event-types")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Custom Events — Send Completions — /events/2026-03/send
# ---------------------------------------------------------------------------
_EVENTS = "/events/2026-03"


@mcp.tool()
async def hubspot_custom_events_send(
    eventName: str,
    email: str | None = None,
    objectId: str | None = None,
    utk: str | None = None,
    occurredAt: str | None = None,
    properties: dict | None = None,
) -> dict:
    """Send a custom behavioral event occurrence.

    eventName must be fully qualified: pe{HubID}_{name}.
    One of email, objectId, or utk is required to identify the contact.
    Rate limit: 1250 req/sec.

    Args:
        eventName: Fully qualified event name (pe{HubID}_{name})
        email: Contact email to associate the event with, optional
        objectId: CRM object ID to associate the event with, optional
        utk: User token (cookie) to identify the contact, optional
        occurredAt: ISO 8601 datetime when the event occurred, optional
        properties: Dict of custom event property name → value pairs, optional

    Returns:
        Empty dict on success (204 response)
    """
    client = get_client()
    body: dict = {"eventName": eventName}
    if email:
        body["email"] = email
    if objectId:
        body["objectId"] = objectId
    if utk:
        body["utk"] = utk
    if occurredAt:
        body["occurredAt"] = occurredAt
    if properties:
        body["properties"] = properties
    try:
        await client.post(f"{_EVENTS}/send", json=body)
        return {"sent": True, "eventName": eventName}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_events_send_batch(
    inputs: list[dict],
) -> dict:
    """Send a batch of custom behavioral event occurrences (max 500).

    Args:
        inputs: List of event completion dicts, each with 'eventName' (fully qualified)
            and at least one of 'email', 'objectId', or 'utk', plus optional
            'occurredAt' and 'properties'

    Returns:
        Empty dict on success (204 response)
    """
    client = get_client()
    try:
        await client.post(f"{_EVENTS}/send/batch", json={"inputs": inputs})
        return {"sent": True, "count": len(inputs)}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Custom Event Definitions — /events/2026-03/event-definitions
# ---------------------------------------------------------------------------
_DEFS = f"{_EVENTS}/event-definitions"


@mcp.tool()
async def hubspot_event_definitions_list(
    limit: int = 10,
    after: str | None = None,
) -> dict:
    """List custom event definitions. Enterprise only.

    Args:
        limit: Max definitions to return (default 10)
        after: Pagination cursor from previous response

    Returns:
        dict with 'results' list and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    try:
        return await client.get(_DEFS, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_definitions_get(
    eventName: str,
) -> dict:
    """Retrieve a custom event definition by name.

    Args:
        eventName: The fully qualified event name

    Returns:
        dict with event definition details (name, label, description, properties, etc.)
    """
    client = get_client()
    try:
        return await client.get(f"{_DEFS}/{eventName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_definitions_create(
    name: str,
    label: str,
    primaryObject: str,
    description: str | None = None,
    customMatchingId: str | None = None,
    includeDefaultProperties: bool | None = None,
) -> dict:
    """Create a custom event definition. Enterprise only.

    Up to 50 custom properties per event. Name cannot be changed after creation.
    Name rules: max 50 chars, lowercase letters + numbers + underscores, must
    start with a letter.

    Args:
        name: Internal event name (max 50 chars, lowercase+numbers+underscores,
            must start with a letter — cannot be changed after creation)
        label: Display label for the event
        primaryObject: Primary CRM object type — CONTACT, COMPANY, DEAL, or TICKET
        description: Event description, optional
        customMatchingId: Custom matching ID for deduplication, optional
        includeDefaultProperties: Whether to include default properties, optional

    Returns:
        dict with the created event definition
    """
    client = get_client()
    body: dict = {
        "name": name,
        "label": label,
        "primaryObject": primaryObject,
    }
    if description:
        body["description"] = description
    if customMatchingId:
        body["customMatchingId"] = customMatchingId
    if includeDefaultProperties is not None:
        body["includeDefaultProperties"] = includeDefaultProperties
    try:
        return await client.post(_DEFS, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_definitions_update(
    eventName: str,
    label: str | None = None,
    description: str | None = None,
) -> dict:
    """Update a custom event definition.

    Can only update label and description — name cannot be changed.

    Args:
        eventName: The fully qualified event name
        label: New display label, optional
        description: New description, optional

    Returns:
        dict with the updated event definition
    """
    client = get_client()
    body: dict = {}
    if label:
        body["label"] = label
    if description:
        body["description"] = description
    try:
        return await client.patch(f"{_DEFS}/{eventName}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_definitions_delete(
    eventName: str,
) -> dict:
    """Delete a custom event definition.

    **PERMANENT** — deleted event definition names cannot be reused.

    Args:
        eventName: The fully qualified event name
    """
    client = get_client()
    try:
        await client.delete(f"{_DEFS}/{eventName}")
        return {"deleted": True, "eventName": eventName}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Custom Event Properties
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_event_properties_create(
    eventName: str,
    name: str,
    label: str,
    type: str,
    description: str | None = None,
    options: list[dict] | None = None,
) -> dict:
    """Create a property on a custom event definition.

    Args:
        eventName: The fully qualified event name
        name: Property internal name
        label: Property display label
        type: Property type — bool, date, datetime, enumeration, number, or string
        description: Property description, optional
        options: List of option dicts for enumeration type (each with 'label',
            'value', 'displayOrder'), optional

    Returns:
        dict with the created property definition
    """
    client = get_client()
    body: dict = {"name": name, "label": label, "type": type}
    if description:
        body["description"] = description
    if options:
        body["options"] = options
    try:
        return await client.post(f"{_DEFS}/{eventName}/property", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_properties_update(
    eventName: str,
    propertyName: str,
    properties: dict | None = None,
) -> dict:
    """Update a property on a custom event definition.

    Args:
        eventName: The fully qualified event name
        propertyName: The property's internal name
        properties: Dict of property fields to update (e.g. label, description, options)

    Returns:
        dict with the updated property definition
    """
    client = get_client()
    try:
        return await client.patch(
            f"{_DEFS}/{eventName}/property/{propertyName}",
            json=properties or {},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_event_properties_delete(
    eventName: str,
    propertyName: str,
) -> dict:
    """Delete a property from a custom event definition.

    Args:
        eventName: The fully qualified event name
        propertyName: The property's internal name
    """
    client = get_client()
    try:
        await client.delete(f"{_DEFS}/{eventName}/property/{propertyName}")
        return {"deleted": True, "eventName": eventName, "propertyName": propertyName}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
