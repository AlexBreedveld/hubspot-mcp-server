"""CRM Objects tool module for the HubSpot MCP Server.

Registers CRUD, batch, search, and merge tools for all standard HubSpot CRM
object types via a factory pattern, plus additional tools for Schemas, Object
Library, Transcriptions, and Subscription Lifecycle management.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# CRM Object Registry
# ---------------------------------------------------------------------------
# (prefix, path_segment, description, has_merge, has_gdpr_delete, is_read_only)

CRM_OBJECTS: list[tuple[str, str, str, bool, bool, bool]] = [
    ("companies", "companies", "HubSpot companies (organizations/accounts)", True, False, False),
    ("contacts", "contacts", "HubSpot contacts (people/leads)", True, True, False),
    ("deals", "0-3", "HubSpot deals (sales opportunities)", True, False, False),
    ("tickets", "tickets", "HubSpot support tickets", True, False, False),
    ("products", "products", "HubSpot products (catalog items)", False, False, False),
    ("line_items", "line_items", "HubSpot line items (quote/order line entries)", False, False, False),
    ("quotes", "quotes", "HubSpot quotes (sales quotes)", False, False, False),
    ("orders", "orders", "HubSpot orders", False, False, False),
    ("invoices", "invoices", "HubSpot invoices", False, False, False),
    ("leads", "leads", "HubSpot leads", False, False, False),
    ("projects", "projects", "HubSpot projects", False, False, False),
    ("contracts", "contracts", "HubSpot contracts", False, False, False),
    ("commerce_subscriptions", "commerce_subscriptions", "HubSpot commerce subscriptions", False, False, False),
    ("commerce_payments", "commerce_payments", "HubSpot commerce payments", False, False, False),
    ("courses", "courses", "HubSpot courses", False, False, False),
    ("services", "services", "HubSpot services", False, False, False),
    ("listings", "listings", "HubSpot listings", False, False, False),
    ("carts", "carts", "HubSpot carts", False, False, False),
    ("appointments", "appointments", "HubSpot appointments", False, False, False),
    (
        "taxes",
        "taxes",
        "HubSpot taxes (for quotes/invoices). Object type ID: 0-86. "
        "Properties: hs_label, hs_type (PERCENT/FIXED), hs_value",
        False,
        False,
        False,
    ),
    (
        "discounts",
        "discounts",
        "HubSpot discounts (for quotes/invoices). Object type ID: 0-84. "
        "Properties: hs_label, hs_type (PERCENT/FIXED), hs_value, hs_duration (ONCE)",
        False,
        False,
        False,
    ),
    (
        "fees",
        "fees",
        "HubSpot fees (for invoices). Object type ID: 0-85. "
        "Properties: hs_label, hs_type (PERCENT/FIXED), hs_value",
        False,
        False,
        False,
    ),
    ("feedback_submissions", "feedback_submissions", "HubSpot feedback/survey submissions", False, False, True),
    ("goal_targets", "goal_targets", "HubSpot goal targets", False, False, False),
    ("deal_splits", "deal_splits", "HubSpot deal splits (batch read/upsert only)", False, False, False),
]

_BASE = "/crm/objects/2026-03"


# ---------------------------------------------------------------------------
# Factory — register tools for each CRM object type
# ---------------------------------------------------------------------------


def _register_crm_object_tools(
    prefix: str,
    seg: str,
    description: str,
    has_merge: bool,
    has_gdpr_delete: bool,
    is_read_only: bool,
) -> None:
    """Create and register MCP tools for a single CRM object type."""

    base_path = f"{_BASE}/{seg}"

    # -- list ---------------------------------------------------------------
    async def _list(
        limit: int = 10,
        after: str | None = None,
        archived: bool = False,
        properties: list[str] | None = None,
    ) -> dict:
        client = get_client()
        params: dict = {"limit": limit, "archived": archived}
        if after:
            params["after"] = after
        if properties:
            params["properties"] = ",".join(properties)
        try:
            return await client.get(base_path, params=params)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _list.__name__ = f"hubspot_{prefix}_list"
    _list.__qualname__ = _list.__name__
    _list.__doc__ = (
        f"List {description} with optional pagination and property filtering.\n\n"
        "Args:\n"
        f"    limit: Number of {prefix} to return (default 10, max 100)\n"
        "    after: Pagination cursor from previous response's paging.next.after\n"
        f"    archived: Whether to include archived {prefix} (default False)\n"
        "    properties: List of property names to include in the response\n\n"
        f"Returns:\n    dict with 'results' list of {prefix} objects and optional 'paging' for next page"
    )
    mcp.tool()(_list)

    # -- get ----------------------------------------------------------------
    async def _get(
        objectId: str,
        properties: list[str] | None = None,
        associations: list[str] | None = None,
    ) -> dict:
        client = get_client()
        params: dict = {}
        if properties:
            params["properties"] = ",".join(properties)
        if associations:
            params["associations"] = ",".join(associations)
        try:
            return await client.get(f"{base_path}/{objectId}", params=params or None)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _get.__name__ = f"hubspot_{prefix}_get"
    _get.__qualname__ = _get.__name__
    _get.__doc__ = (
        f"Get a single record from {description} by ID.\n\n"
        "Args:\n"
        "    objectId: The HubSpot object ID\n"
        "    properties: List of property names to include in the response\n"
        "    associations: List of association types to retrieve (e.g. ['contacts', 'companies'])\n\n"
        "Returns:\n    dict with the object's id, properties, createdAt, updatedAt, etc."
    )
    mcp.tool()(_get)

    # -- create -------------------------------------------------------------
    if not is_read_only:
        async def _create(
            properties: dict[str, str],
            associations: list[dict] | None = None,
        ) -> dict:
            client = get_client()
            body: dict = {"properties": properties}
            if associations:
                body["associations"] = associations
            try:
                return await client.post(base_path, json=body)
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _create.__name__ = f"hubspot_{prefix}_create"
        _create.__qualname__ = _create.__name__
        _create.__doc__ = (
            f"Create a new record in {description}.\n\n"
            "Args:\n"
            "    properties: Dict of property name → value pairs for the new record\n"
            "    associations: Optional list of association objects, each with 'to' (id) "
            "and 'types' (list of AssociationSpec with associationCategory and associationTypeId)\n\n"
            "Returns:\n    dict with the created object's id, properties, createdAt, etc."
        )
        mcp.tool()(_create)

    # -- update -------------------------------------------------------------
    if not is_read_only:
        async def _update(
            objectId: str,
            properties: dict[str, str],
        ) -> dict:
            client = get_client()
            try:
                return await client.patch(f"{base_path}/{objectId}", json={"properties": properties})
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _update.__name__ = f"hubspot_{prefix}_update"
        _update.__qualname__ = _update.__name__
        _update.__doc__ = (
            f"Update an existing record in {description}.\n\n"
            "Args:\n"
            "    objectId: The HubSpot object ID to update\n"
            "    properties: Dict of property name → value pairs to update\n\n"
            "Returns:\n    dict with the updated object's id, properties, updatedAt, etc."
        )
        mcp.tool()(_update)

    # -- delete -------------------------------------------------------------
    if not is_read_only:
        async def _delete(objectId: str) -> dict:
            client = get_client()
            try:
                await client.delete(f"{base_path}/{objectId}")
                return {"success": True, "message": f"{prefix} {objectId} archived successfully"}
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _delete.__name__ = f"hubspot_{prefix}_delete"
        _delete.__qualname__ = _delete.__name__
        _delete.__doc__ = (
            f"Archive (soft-delete) a record from {description}.\n\n"
            "The record is moved to the recycling bin and can be restored.\n\n"
            "Args:\n"
            "    objectId: The HubSpot object ID to archive\n\n"
            "Returns:\n    dict confirming successful archival"
        )
        mcp.tool()(_delete)

    # -- search -------------------------------------------------------------
    async def _search(
        query: str | None = None,
        filterGroups: list[dict] | None = None,
        properties: list[str] | None = None,
        limit: int = 10,
        after: int | None = None,
        sorts: list[dict] | None = None,
    ) -> dict:
        client = get_client()
        body: dict = {"limit": limit}
        if query:
            body["query"] = query
        if filterGroups:
            body["filterGroups"] = filterGroups
        if properties:
            body["properties"] = properties
        if after is not None:
            body["after"] = after
        if sorts:
            body["sorts"] = sorts
        try:
            return await client.post(f"{base_path}/search", json=body)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _search.__name__ = f"hubspot_{prefix}_search"
    _search.__qualname__ = _search.__name__
    _search.__doc__ = (
        f"Search {description} using filters, query text, and sorting.\n\n"
        "Args:\n"
        "    query: Full-text search query string\n"
        "    filterGroups: Filter groups (OR between groups, AND within). Each group has a "
        "'filters' list where each filter has propertyName, operator (EQ, NEQ, LT, LTE, GT, "
        "GTE, HAS_PROPERTY, NOT_HAS_PROPERTY, CONTAINS_TOKEN, NOT_CONTAINS_TOKEN, IN, NOT_IN, "
        "BETWEEN), and value/values/highValue as needed\n"
        "    properties: List of property names to include in results\n"
        f"    limit: Max results to return (default 10, max 200)\n"
        "    after: Offset for pagination\n"
        '    sorts: Sort orders, e.g. [{"propertyName": "createdate", "direction": "DESCENDING"}]\n\n'
        "Returns:\n    dict with 'results' list and 'total' count"
    )
    mcp.tool()(_search)

    # -- batch_create -------------------------------------------------------
    if not is_read_only:
        async def _batch_create(inputs: list[dict]) -> dict:
            client = get_client()
            try:
                return await client.post(f"{base_path}/batch/create", json={"inputs": inputs})
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _batch_create.__name__ = f"hubspot_{prefix}_batch_create"
        _batch_create.__qualname__ = _batch_create.__name__
        _batch_create.__doc__ = (
            f"Create a batch of {description} records (max 100 per request).\n\n"
            "Args:\n"
            "    inputs: List of objects to create, each with a 'properties' dict\n\n"
            "Returns:\n    dict with 'results' list of created objects and 'status'"
        )
        mcp.tool()(_batch_create)

    # -- batch_read ---------------------------------------------------------
    async def _batch_read(
        inputs: list[dict],
        properties: list[str] | None = None,
        idProperty: str | None = None,
    ) -> dict:
        client = get_client()
        body: dict = {"inputs": inputs}
        if properties:
            body["properties"] = properties
        if idProperty:
            body["idProperty"] = idProperty
        try:
            return await client.post(f"{base_path}/batch/read", json=body)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_read.__name__ = f"hubspot_{prefix}_batch_read"
    _batch_read.__qualname__ = _batch_read.__name__
    _batch_read.__doc__ = (
        f"Read a batch of {description} records by ID (max 100 per request).\n\n"
        "Args:\n"
        '    inputs: List of objects with \'id\' field, e.g. [{{"id": "123"}}]\n'
        "    properties: List of property names to include in each result\n"
        "    idProperty: The property to use as the unique identifier (default: 'id')\n\n"
        "Returns:\n    dict with 'results' list of objects and 'status'"
    )
    mcp.tool()(_batch_read)

    # -- batch_update -------------------------------------------------------
    if not is_read_only:
        async def _batch_update(inputs: list[dict]) -> dict:
            client = get_client()
            try:
                return await client.post(f"{base_path}/batch/update", json={"inputs": inputs})
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _batch_update.__name__ = f"hubspot_{prefix}_batch_update"
        _batch_update.__qualname__ = _batch_update.__name__
        _batch_update.__doc__ = (
            f"Update a batch of {description} records (max 100 per request).\n\n"
            "Args:\n"
            "    inputs: List of objects to update, each with 'id' and 'properties' dict\n\n"
            "Returns:\n    dict with 'results' list of updated objects and 'status'"
        )
        mcp.tool()(_batch_update)

    # -- batch_archive ------------------------------------------------------
    if not is_read_only:
        async def _batch_archive(inputs: list[dict]) -> dict:
            client = get_client()
            try:
                await client.post(f"{base_path}/batch/archive", json={"inputs": inputs})
                return {"success": True, "message": f"Batch of {prefix} archived successfully"}
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _batch_archive.__name__ = f"hubspot_{prefix}_batch_archive"
        _batch_archive.__qualname__ = _batch_archive.__name__
        _batch_archive.__doc__ = (
            f"Archive (soft-delete) a batch of {description} records (max 100 per request).\n\n"
            "Args:\n"
            '    inputs: List of objects with \'id\' field to archive, e.g. [{{"id": "123"}}]\n\n'
            "Returns:\n    dict confirming successful batch archival"
        )
        mcp.tool()(_batch_archive)

    # -- batch_upsert -------------------------------------------------------
    if not is_read_only:
        async def _batch_upsert(inputs: list[dict]) -> dict:
            client = get_client()
            try:
                return await client.post(f"{base_path}/batch/upsert", json={"inputs": inputs})
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _batch_upsert.__name__ = f"hubspot_{prefix}_batch_upsert"
        _batch_upsert.__qualname__ = _batch_upsert.__name__
        _batch_upsert.__doc__ = (
            f"Create or update a batch of {description} records by unique property values "
            "(max 100 per request).\n\n"
            "Args:\n"
            "    inputs: List of objects, each with 'id' (unique property value), 'idProperty' "
            "(name of the unique property), and 'properties' dict\n\n"
            "Returns:\n    dict with 'results' list of upserted objects and 'status'"
        )
        mcp.tool()(_batch_upsert)

    # -- merge --------------------------------------------------------------
    if has_merge:
        async def _merge(
            primaryObjectId: str,
            objectIdToMerge: str,
        ) -> dict:
            client = get_client()
            try:
                return await client.post(
                    f"{base_path}/merge",
                    json={
                        "primaryObjectId": primaryObjectId,
                        "objectIdToMerge": objectIdToMerge,
                    },
                )
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _merge.__name__ = f"hubspot_{prefix}_merge"
        _merge.__qualname__ = _merge.__name__
        _merge.__doc__ = (
            f"Merge two {description} records into one.\n\n"
            "The secondary record is merged into the primary record. Property values from "
            "the primary record take precedence. Associations from both records are preserved.\n\n"
            "Args:\n"
            "    primaryObjectId: The ID of the record to keep (primary)\n"
            "    objectIdToMerge: The ID of the record to merge into the primary\n\n"
            "Returns:\n    dict with the merged object"
        )
        mcp.tool()(_merge)

    # -- GDPR delete (contacts only) ----------------------------------------
    if has_gdpr_delete:
        async def _gdpr_delete(
            objectId: str,
            idProperty: str = "id",
        ) -> dict:
            client = get_client()
            try:
                await client.post(
                    f"{base_path}/gdpr-delete",
                    json={"objectId": objectId, "idProperty": idProperty},
                )
                return {"success": True, "message": f"{prefix} {objectId} GDPR-deleted successfully"}
            except HubSpotError as e:
                return {"error": str(e), "status_code": e.status_code}

        _gdpr_delete.__name__ = f"hubspot_{prefix}_gdpr_delete"
        _gdpr_delete.__qualname__ = _gdpr_delete.__name__
        _gdpr_delete.__doc__ = (
            f"Permanently delete a record from {description} in compliance with GDPR.\n\n"
            "Unlike regular archive/delete, this is a PERMANENT deletion that cannot be undone. "
            "Use this when fulfilling data erasure requests under GDPR or similar regulations.\n\n"
            "Args:\n"
            "    objectId: The value of the identifying property for the record to delete\n"
            "    idProperty: The property used to identify the record (default: 'id'). "
            "Can also be 'email' for contacts.\n\n"
            "Returns:\n    dict confirming successful GDPR deletion"
        )
        mcp.tool()(_gdpr_delete)


# Register tools for all standard CRM object types
for _prefix, _seg, _desc, _merge, _gdpr, _ro in CRM_OBJECTS:
    _register_crm_object_tools(_prefix, _seg, _desc, _merge, _gdpr, _ro)


# ---------------------------------------------------------------------------
# Schemas (Custom Object Types)
# ---------------------------------------------------------------------------

_SCHEMAS_BASE = "/crm-object-schemas/2026-03/schemas"


@mcp.tool()
async def hubspot_schemas_list() -> dict:
    """List all CRM object schemas (both standard and custom object type definitions).

    Returns a list of all object type definitions available in the portal, including
    standard objects (contacts, companies, deals, etc.) and custom objects.

    Returns:
        dict with 'results' list of schema objects, each containing name, labels,
        properties, associations, and other metadata
    """
    client = get_client()
    try:
        return await client.get(_SCHEMAS_BASE)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_schemas_get(objectType: str) -> dict:
    """Get a single CRM object schema by object type.

    Retrieves the full schema definition for a specific object type, including
    all properties, associations, labels, and configuration.

    Args:
        objectType: The object type identifier — either a fullyQualifiedName
            (e.g. 'p12345_my_object'), objectTypeId (e.g. '2-1234567'),
            or standard object name (e.g. 'CONTACT', 'COMPANY', 'DEAL')

    Returns:
        dict with the schema definition including name, labels, properties,
        associations, primaryDisplayProperty, etc.
    """
    client = get_client()
    try:
        return await client.get(f"{_SCHEMAS_BASE}/{objectType}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_schemas_create(
    name: str,
    labels: dict,
    properties: list[dict],
    associatedObjects: list[str] | None = None,
    primaryDisplayProperty: str | None = None,
    description: str | None = None,
) -> dict:
    """Create a new custom object schema in HubSpot (requires Enterprise tier).

    Defines a new CRM object type with its properties, labels, and initial
    associations. Note: object name and labels cannot be changed after creation.

    Args:
        name: Internal name for the object type (lowercase, no spaces)
        labels: Display labels dict with 'singular' and 'plural' keys
            (e.g. {"singular": "Car", "plural": "Cars"})
        properties: List of property definitions, each with at least 'name', 'label',
            'type' (string, number, date, datetime, enumeration), and 'fieldType'
            (text, textarea, number, date, select, checkbox, etc.)
        associatedObjects: Optional list of object types to associate with
            (e.g. ['CONTACT', 'COMPANY'])
        primaryDisplayProperty: Name of the property to use as the primary display
        description: Optional description of the custom object type

    Returns:
        dict with the created schema including its objectTypeId and fullyQualifiedName
    """
    client = get_client()
    body: dict = {
        "name": name,
        "labels": labels,
        "properties": properties,
    }
    if associatedObjects:
        body["associatedObjects"] = associatedObjects
    if primaryDisplayProperty:
        body["primaryDisplayProperty"] = primaryDisplayProperty
    if description:
        body["description"] = description
    try:
        return await client.post(_SCHEMAS_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_schemas_update(
    objectType: str,
    properties: dict | None = None,
) -> dict:
    """Update an existing custom object schema.

    Note: object name and labels cannot be changed after creation. Only certain
    schema attributes (e.g. property definitions) can be modified.

    Args:
        objectType: The object type identifier (fullyQualifiedName, objectTypeId,
            or standard name)
        properties: Dict of schema attributes to update

    Returns:
        dict with the updated schema definition
    """
    client = get_client()
    body = properties or {}
    try:
        return await client.patch(f"{_SCHEMAS_BASE}/{objectType}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_schemas_delete(objectType: str) -> dict:
    """Delete a custom object schema.

    WARNING: All records of this object type must be deleted before the schema
    can be removed. This action cannot be undone.

    Args:
        objectType: The object type identifier (fullyQualifiedName or objectTypeId)

    Returns:
        dict confirming successful deletion
    """
    client = get_client()
    try:
        await client.delete(f"{_SCHEMAS_BASE}/{objectType}")
        return {"success": True, "message": f"Schema '{objectType}' deleted successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Object Library
# ---------------------------------------------------------------------------

_OBJECT_LIBRARY_BASE = "/crm/object-library/2026-03/enablement"


@mcp.tool()
async def hubspot_object_library_list() -> dict:
    """List enablement statuses for all activatable CRM object types.

    Returns a map of object type IDs to their enablement (activated/deactivated)
    status. Activatable types include Appointments (0-421), Carts (0-142),
    Courses (0-410), Listings (0-420), and Services (0-162).

    Note: Activation must be done in the HubSpot UI; this is read-only.

    Returns:
        dict with 'enablementByObjectTypeId' map
    """
    client = get_client()
    try:
        return await client.get(_OBJECT_LIBRARY_BASE)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_object_library_get(objectTypeId: str) -> dict:
    """Get the enablement status for a specific CRM object type.

    Args:
        objectTypeId: The numeric object type ID (e.g. '0-421' for Appointments,
            '0-142' for Carts, '0-410' for Courses, '0-420' for Listings,
            '0-162' for Services)

    Returns:
        dict with 'enablement' boolean indicating whether the type is activated
    """
    client = get_client()
    try:
        return await client.get(f"{_OBJECT_LIBRARY_BASE}/{objectTypeId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Transcriptions
# ---------------------------------------------------------------------------

_TRANSCRIPTS_BASE = "/crm/extensions/calling/2026-03/transcripts"


@mcp.tool()
async def hubspot_transcriptions_create(
    engagementId: str,
    utterances: list[dict],
) -> dict:
    """Create a call transcript linked to an engagement in HubSpot.

    Associates a transcript with an existing call engagement. Each utterance
    represents a segment of speech by a specific speaker.

    Args:
        engagementId: The ID of the call engagement to attach the transcript to
        utterances: List of utterance objects, each with:
            - text (str): The spoken text
            - speaker (dict): Speaker info with 'name', optionally 'id' and 'email'
            - startTimeMillis (int): Start time in milliseconds from call start
            - endTimeMillis (int): End time in milliseconds from call start
            - languageCode (str): Language code (e.g. 'en-US')

    Returns:
        dict with the created transcript including id, engagementId, utterances,
        createdAt, and updatedAt
    """
    client = get_client()
    body: dict = {
        "engagementId": engagementId,
        "transcriptCreateUtterances": utterances,
    }
    try:
        return await client.post(_TRANSCRIPTS_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_transcriptions_get(transcriptId: str) -> dict:
    """Get a call transcript by ID.

    Args:
        transcriptId: The ID of the transcript to retrieve

    Returns:
        dict with the transcript including id, engagementId, utterances,
        transcriptSource, createdAt, and updatedAt
    """
    client = get_client()
    try:
        return await client.get(f"{_TRANSCRIPTS_BASE}/{transcriptId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_transcriptions_delete(transcriptId: str) -> dict:
    """Delete a call transcript by ID.

    Args:
        transcriptId: The ID of the transcript to delete

    Returns:
        dict confirming successful deletion
    """
    client = get_client()
    try:
        await client.delete(f"{_TRANSCRIPTS_BASE}/{transcriptId}")
        return {"success": True, "message": f"Transcript {transcriptId} deleted successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Subscription Lifecycle (Beta)
# ---------------------------------------------------------------------------

_SUBSCRIPTION_BASE = "/payments-subscriptions/2026-09-beta/subscriptions/crm"


@mcp.tool()
async def hubspot_subscription_lifecycle_cancel(objectId: str) -> dict:
    """Cancel a commerce subscription in HubSpot (Beta).

    Permanently cancels a subscription. This action cannot be undone.

    Args:
        objectId: The CRM object ID of the subscription to cancel

    Returns:
        dict confirming successful cancellation
    """
    client = get_client()
    try:
        result = await client.post(f"{_SUBSCRIPTION_BASE}/{objectId}/cancel")
        return result or {"success": True, "message": f"Subscription {objectId} cancelled successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_subscription_lifecycle_pause(
    objectId: str,
    pauseReason: str | None = None,
) -> dict:
    """Pause a commerce subscription in HubSpot (Beta).

    Temporarily pauses billing for a subscription. The subscription can be
    unpaused later.

    Args:
        objectId: The CRM object ID of the subscription to pause
        pauseReason: Optional reason for pausing the subscription

    Returns:
        dict confirming successful pause
    """
    client = get_client()
    body: dict = {}
    if pauseReason:
        body["pauseReason"] = pauseReason
    try:
        result = await client.post(f"{_SUBSCRIPTION_BASE}/{objectId}/pause", json=body or None)
        return result or {"success": True, "message": f"Subscription {objectId} paused successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_subscription_lifecycle_unpause(
    objectId: str,
    proposedNextBillingDate: str,
) -> dict:
    """Unpause (resume) a commerce subscription in HubSpot (Beta).

    Resumes billing for a previously paused subscription. A proposed next
    billing date is required.

    Args:
        objectId: The CRM object ID of the subscription to unpause
        proposedNextBillingDate: The proposed next billing date (REQUIRED).
            Format: ISO 8601 date string (e.g. '2024-03-15')

    Returns:
        dict confirming successful unpause
    """
    client = get_client()
    body: dict = {"proposedNextBillingDate": proposedNextBillingDate}
    try:
        result = await client.post(f"{_SUBSCRIPTION_BASE}/{objectId}/unpause", json=body)
        return result or {"success": True, "message": f"Subscription {objectId} unpaused successfully"}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
