"""CRM Engagements — Calls, Emails, Meetings, Notes, Tasks, Postal Mail, Communications, Goal Targets, Forecasts, Forecast Types.

All 8 standard engagement types share the same CRUD / batch / search pattern
at ``/crm/v3/objects/{type}``.  A factory function registers the full set of
11 tools per type.  Forecasts and Forecast Types are read-only and registered
separately.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.server import mcp
from hubspot_mcp_server.client import get_client, HubSpotError


# ---------------------------------------------------------------------------
# Engagement type metadata
# ---------------------------------------------------------------------------

_ENGAGEMENT_TYPES: list[dict[str, Any]] = [
    {
        "type": "calls",
        "id_param": "callId",
        "label": "call",
        "label_plural": "calls",
        "create_docstring": (
            "Create a HubSpot call engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp (required) — when the call occurred\n"
            "- hs_call_body — call description / notes\n"
            "- hs_call_direction — INBOUND or OUTBOUND\n"
            "- hs_call_status — BUSY, COMPLETED, FAILED, IN_PROGRESS, NO_ANSWER, etc.\n"
            "- hs_call_duration — duration in milliseconds\n"
            "- hs_call_from_number — caller phone number\n"
            "- hs_call_to_number — callee phone number\n"
            "- hs_call_recording_url — HTTPS URL to .mp3/.wav recording\n"
            "- hubspot_owner_id — owner of the engagement"
        ),
    },
    {
        "type": "emails",
        "id_param": "emailId",
        "label": "email",
        "label_plural": "emails",
        "delete_warning": (
            "\n\n**WARNING**: Deleting a CRM email is PERMANENT — "
            "there is no recycling bin."
        ),
        "create_docstring": (
            "Create a HubSpot email engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp (required) — when the email was sent/received\n"
            "- hs_email_direction — EMAIL, INCOMING_EMAIL, or FORWARDED_EMAIL\n"
            "- hs_email_subject — email subject line\n"
            "- hs_email_text — plain-text body\n"
            "- hs_email_html — HTML body\n"
            "- hs_email_headers — JSON string with from/to/cc/bcc addresses\n"
            "- hs_email_status — BOUNCED, FAILED, SCHEDULED, SENDING, SENT\n"
            "- hubspot_owner_id — owner of the engagement\n\n"
            "**WARNING**: Deleting CRM emails is PERMANENT (no recycling bin)."
        ),
    },
    {
        "type": "meetings",
        "id_param": "meetingId",
        "label": "meeting",
        "label_plural": "meetings",
        "create_docstring": (
            "Create a HubSpot meeting engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp (required) — defaults to hs_meeting_start_time if omitted\n"
            "- hs_meeting_title — meeting title\n"
            "- hs_meeting_body — meeting description\n"
            "- hs_meeting_start_time — ISO 8601 start time\n"
            "- hs_meeting_end_time — ISO 8601 end time\n"
            "- hs_meeting_outcome — SCHEDULED, COMPLETED, RESCHEDULED, NO_SHOW, or CANCELED\n"
            "- hs_meeting_location — meeting location\n"
            "- hubspot_owner_id — owner of the engagement"
        ),
    },
    {
        "type": "notes",
        "id_param": "noteId",
        "label": "note",
        "label_plural": "notes",
        "create_docstring": (
            "Create a HubSpot note engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp (required) — when the note was created\n"
            "- hs_note_body — note body content (max 65 536 characters)\n"
            "- hubspot_owner_id — owner of the engagement"
        ),
    },
    {
        "type": "tasks",
        "id_param": "taskId",
        "label": "task",
        "label_plural": "tasks",
        "create_docstring": (
            "Create a HubSpot task engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp (required) — the task's DUE DATE\n"
            "- hs_task_subject — task title / subject\n"
            "- hs_task_body — task description\n"
            "- hs_task_status — COMPLETED or NOT_STARTED\n"
            "- hs_task_priority — LOW, MEDIUM, or HIGH\n"
            "- hs_task_type — EMAIL, CALL, or TODO\n"
            "- hubspot_owner_id — owner of the engagement"
        ),
    },
    {
        "type": "postal_mail",
        "id_param": "postalMailId",
        "label": "postal mail",
        "label_plural": "postal mail",
        "create_docstring": (
            "Create a HubSpot postal mail engagement.\n\n"
            "Properties should include:\n"
            "- hs_timestamp — when the postal mail was sent/received\n"
            "- hs_postal_mail_body — body content\n"
            "- hubspot_owner_id — owner of the engagement"
        ),
    },
    {
        "type": "communications",
        "id_param": "communicationId",
        "label": "communication",
        "label_plural": "communications",
        "create_docstring": (
            "Create a HubSpot communication engagement.\n\n"
            "Properties should include:\n"
            "- hs_communication_channel_type (REQUIRED) — WHATS_APP, LINKEDIN_MESSAGE, or SMS\n"
            "- hs_communication_logged_from — must be 'CRM'\n"
            "- hs_communication_body — message body\n"
            "- hs_timestamp — when the communication occurred\n"
            "- hubspot_owner_id — owner of the engagement\n\n"
            "NOTE: This is NOT for marketing SMS messages."
        ),
    },
    {
        "type": "goal_targets",
        "id_param": "goalTargetId",
        "label": "goal target",
        "label_plural": "goal targets",
        "create_docstring": (
            "Create a HubSpot goal target.\n\n"
            "Properties should include:\n"
            "- hs_goal_name — name of the goal\n"
            "- hs_group_correlation_uuid — links all time slices in one goal family\n"
            "- hs_goal_target_group_id — identifies the target group\n"
            "- hs_start_datetime — start of the time slice (ISO 8601)\n"
            "- hs_end_datetime — end of the time slice (ISO 8601)\n"
            "- hs_target_amount — target amount for the slice\n"
            "- hs_milestone — milestone value\n"
            "- hubspot_owner_id — owner of the goal\n\n"
            "TIP: Use batch_create to create all time slices at once with the "
            "same hs_group_correlation_uuid."
        ),
    },
]


# ---------------------------------------------------------------------------
# Factory — registers 11 tools per engagement type
# ---------------------------------------------------------------------------

def _register_engagement_tools(cfg: dict[str, Any]) -> None:
    """Register the full set of CRUD / batch / search tools for one engagement type."""

    obj_type: str = cfg["type"]
    id_param: str = cfg["id_param"]
    label: str = cfg["label"]
    label_plural: str = cfg["label_plural"]
    create_doc: str = cfg["create_docstring"]
    delete_warning: str = cfg.get("delete_warning", "")
    base = f"/crm/v3/objects/{obj_type}"

    # ── List ───────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_list")
    async def _list(
        limit: int = 10,
        after: str | None = None,
        properties: list[str] | None = None,
        associations: list[str] | None = None,
        archived: bool = False,
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""List HubSpot {_label_plural}.

        Args:
            limit: Maximum number of results (default 10, max 100).
            after: Cursor token for pagination.
            properties: List of property names to include in the response.
            associations: List of association types to include.
            archived: Whether to return only archived records.

        Returns:
            Paginated list of {_label_plural}.
        """
        params: dict[str, Any] = {"limit": limit, "archived": archived}
        if after:
            params["after"] = after
        if properties:
            params["properties"] = ",".join(properties)
        if associations:
            params["associations"] = ",".join(associations)
        try:
            client = get_client()
            return await client.get(_base, params=params)  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _list.__doc__ = (
        f"List HubSpot {label_plural}.\n\n"
        f"Args:\n"
        f"    limit: Maximum number of results (default 10, max 100).\n"
        f"    after: Cursor token for pagination.\n"
        f"    properties: List of property names to include in the response.\n"
        f"    associations: List of association types to include.\n"
        f"    archived: Whether to return only archived records.\n\n"
        f"Returns:\n"
        f"    Paginated list of {label_plural}."
    )

    # ── Get ────────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_get")
    async def _get(
        id: str,
        properties: list[str] | None = None,
        associations: list[str] | None = None,
        archived: bool = False,
        *,
        _base: str = base,
        _id_param: str = id_param,
        _label: str = label,
    ) -> dict[str, Any]:
        f"""Get a HubSpot {_label} by its {_id_param}.

        Args:
            id: The {_id_param} of the {_label} to retrieve.
            properties: List of property names to include.
            associations: List of association types to include.
            archived: Whether to retrieve archived record.

        Returns:
            The {_label} record.
        """
        params: dict[str, Any] = {"archived": archived}
        if properties:
            params["properties"] = ",".join(properties)
        if associations:
            params["associations"] = ",".join(associations)
        try:
            client = get_client()
            return await client.get(f"{_base}/{id}", params=params)  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _get.__doc__ = (
        f"Get a HubSpot {label} by its {id_param}.\n\n"
        f"Args:\n"
        f"    id: The {id_param} of the {label} to retrieve.\n"
        f"    properties: List of property names to include.\n"
        f"    associations: List of association types to include.\n"
        f"    archived: Whether to retrieve archived record.\n\n"
        f"Returns:\n"
        f"    The {label} record."
    )

    # ── Create ─────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_create")
    async def _create(
        properties: dict[str, str],
        associations: list[dict[str, Any]] | None = None,
        *,
        _base: str = base,
        _label: str = label,
    ) -> dict[str, Any]:
        f"""Create a HubSpot {_label}."""
        body: dict[str, Any] = {"properties": properties}
        if associations:
            body["associations"] = associations
        try:
            client = get_client()
            return await client.post(_base, json=body)  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _create.__doc__ = create_doc + (
        f"\n\nArgs:\n"
        f"    properties: Dictionary of property name → value pairs.\n"
        f"    associations: Optional list of association objects to link on creation.\n\n"
        f"Returns:\n"
        f"    The newly created {label} record."
    )

    # ── Update ─────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_update")
    async def _update(
        id: str,
        properties: dict[str, str],
        *,
        _base: str = base,
        _id_param: str = id_param,
        _label: str = label,
    ) -> dict[str, Any]:
        f"""Update a HubSpot {_label}.

        Args:
            id: The {_id_param} of the {_label} to update.
            properties: Dictionary of property name → value pairs to update.

        Returns:
            The updated {_label} record.
        """
        try:
            client = get_client()
            return await client.patch(f"{_base}/{id}", json={"properties": properties})  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _update.__doc__ = (
        f"Update a HubSpot {label}.\n\n"
        f"Args:\n"
        f"    id: The {id_param} of the {label} to update.\n"
        f"    properties: Dictionary of property name → value pairs to update.\n\n"
        f"Returns:\n"
        f"    The updated {label} record."
    )

    # ── Delete ─────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_delete")
    async def _delete(
        id: str,
        *,
        _base: str = base,
        _id_param: str = id_param,
        _label: str = label,
        _delete_warning: str = delete_warning,
    ) -> dict[str, Any]:
        f"""Delete (archive) a HubSpot {_label}."""
        try:
            client = get_client()
            result = await client.delete(f"{_base}/{id}")
            return result or {"status": "deleted"}  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _delete.__doc__ = (
        f"Delete (archive) a HubSpot {label}.\n\n"
        f"Args:\n"
        f"    id: The {id_param} of the {label} to delete.\n\n"
        f"Returns:\n"
        f"    Confirmation of deletion."
        + delete_warning
    )

    # ── Search ─────────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_search")
    async def _search(
        filter_groups: list[dict[str, Any]],
        sorts: list[dict[str, str]] | None = None,
        properties: list[str] | None = None,
        limit: int = 10,
        after: str | None = None,
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""Search HubSpot {_label_plural} using filter groups.

        Args:
            filter_groups: List of filter group objects. Each group has a
                ``filters`` list with objects containing ``propertyName``,
                ``operator``, and ``value``.
            sorts: Optional list of sort objects (``propertyName`` + ``direction``).
            properties: List of property names to include in results.
            limit: Maximum results to return (default 10, max 100).
            after: Cursor for pagination.

        Returns:
            Search results with matching {_label_plural}.
        """
        body: dict[str, Any] = {"filterGroups": filter_groups, "limit": limit}
        if sorts:
            body["sorts"] = sorts
        if properties:
            body["properties"] = properties
        if after:
            body["after"] = after
        try:
            client = get_client()
            return await client.post(f"{_base}/search", json=body)  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _search.__doc__ = (
        f"Search HubSpot {label_plural} using filter groups.\n\n"
        f"Args:\n"
        f"    filter_groups: List of filter group objects. Each group has a\n"
        f"        ``filters`` list with objects containing ``propertyName``,\n"
        f"        ``operator``, and ``value``.\n"
        f"    sorts: Optional list of sort objects (``propertyName`` + ``direction``).\n"
        f"    properties: List of property names to include in results.\n"
        f"    limit: Maximum results to return (default 10, max 100).\n"
        f"    after: Cursor for pagination.\n\n"
        f"Returns:\n"
        f"    Search results with matching {label_plural}."
    )

    # ── Batch Create ───────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_batch_create")
    async def _batch_create(
        inputs: list[dict[str, Any]],
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""Batch-create HubSpot {_label_plural}.

        Args:
            inputs: List of objects, each with a ``properties`` dict
                (and optional ``associations`` list).

        Returns:
            Batch result with created {_label_plural}.
        """
        try:
            client = get_client()
            return await client.post(f"{_base}/batch/create", json={"inputs": inputs})  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_create.__doc__ = (
        f"Batch-create HubSpot {label_plural}.\n\n"
        f"Args:\n"
        f"    inputs: List of objects, each with a ``properties`` dict\n"
        f"        (and optional ``associations`` list).\n\n"
        f"Returns:\n"
        f"    Batch result with created {label_plural}."
    )

    # ── Batch Read ─────────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_batch_read")
    async def _batch_read(
        inputs: list[dict[str, str]],
        properties: list[str] | None = None,
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""Batch-read HubSpot {_label_plural} by ID.

        Args:
            inputs: List of objects each containing an ``id`` key.
            properties: Optional list of property names to return.

        Returns:
            Batch result with requested {_label_plural}.
        """
        body: dict[str, Any] = {"inputs": inputs}
        if properties:
            body["properties"] = properties
        try:
            client = get_client()
            return await client.post(f"{_base}/batch/read", json=body)  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_read.__doc__ = (
        f"Batch-read HubSpot {label_plural} by ID.\n\n"
        f"Args:\n"
        f"    inputs: List of objects each containing an ``id`` key.\n"
        f"    properties: Optional list of property names to return.\n\n"
        f"Returns:\n"
        f"    Batch result with requested {label_plural}."
    )

    # ── Batch Update ───────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_batch_update")
    async def _batch_update(
        inputs: list[dict[str, Any]],
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""Batch-update HubSpot {_label_plural}.

        Args:
            inputs: List of objects, each with ``id`` and ``properties`` dict.

        Returns:
            Batch result with updated {_label_plural}.
        """
        try:
            client = get_client()
            return await client.post(f"{_base}/batch/update", json={"inputs": inputs})  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_update.__doc__ = (
        f"Batch-update HubSpot {label_plural}.\n\n"
        f"Args:\n"
        f"    inputs: List of objects, each with ``id`` and ``properties`` dict.\n\n"
        f"Returns:\n"
        f"    Batch result with updated {label_plural}."
    )

    # ── Batch Archive ──────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_batch_archive")
    async def _batch_archive(
        inputs: list[dict[str, str]],
        *,
        _base: str = base,
        _label_plural: str = label_plural,
        _delete_warning: str = delete_warning,
    ) -> dict[str, Any]:
        f"""Batch-archive (delete) HubSpot {_label_plural}."""
        try:
            client = get_client()
            result = await client.post(f"{_base}/batch/archive", json={"inputs": inputs})
            return result or {"status": "archived"}  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_archive.__doc__ = (
        f"Batch-archive (delete) HubSpot {label_plural}.\n\n"
        f"Args:\n"
        f"    inputs: List of objects each containing an ``id`` key.\n\n"
        f"Returns:\n"
        f"    Confirmation of batch archive."
        + delete_warning
    )

    # ── Batch Upsert ───────────────────────────────────────────────────
    @mcp.tool(name=f"hubspot_{obj_type}_batch_upsert")
    async def _batch_upsert(
        inputs: list[dict[str, Any]],
        *,
        _base: str = base,
        _label_plural: str = label_plural,
    ) -> dict[str, Any]:
        f"""Batch-upsert HubSpot {_label_plural}.

        Creates records that don't exist and updates those that do
        (matched by a unique identifier in each input).

        Args:
            inputs: List of objects, each with ``properties`` dict and
                an ``id`` or ``idProperty`` for matching.

        Returns:
            Batch result with upserted {_label_plural}.
        """
        try:
            client = get_client()
            return await client.post(f"{_base}/batch/upsert", json={"inputs": inputs})  # type: ignore[return-value]
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _batch_upsert.__doc__ = (
        f"Batch-upsert HubSpot {label_plural}.\n\n"
        f"Creates records that don't exist and updates those that do\n"
        f"(matched by a unique identifier in each input).\n\n"
        f"Args:\n"
        f"    inputs: List of objects, each with ``properties`` dict and\n"
        f"        an ``id`` or ``idProperty`` for matching.\n\n"
        f"Returns:\n"
        f"    Batch result with upserted {label_plural}."
    )


# Register all 8 standard engagement types (11 tools each = 88 tools)
for _cfg in _ENGAGEMENT_TYPES:
    _register_engagement_tools(_cfg)


# ---------------------------------------------------------------------------
# Forecasts (read-only, different base path)
# ---------------------------------------------------------------------------

@mcp.tool()
async def hubspot_forecasts_list(
    limit: int = 10,
    after: str | None = None,
    properties: list[str] | None = None,
) -> dict[str, Any]:
    """List HubSpot forecasts (read-only).

    Forecasts represent predicted revenue or other metrics. This endpoint uses
    a different base path than standard CRM objects.

    Args:
        limit: Maximum number of results (default 10, max 100).
        after: Cursor token for pagination.
        properties: List of property names to include in the response.

    Returns:
        Paginated list of forecasts.
    """
    params: dict[str, Any] = {"limit": limit}
    if after:
        params["after"] = after
    if properties:
        params["properties"] = ",".join(properties)
    try:
        client = get_client()
        return await client.get("/crm/objects/v3/forecasts", params=params)  # type: ignore[return-value]
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forecasts_get(
    object_id: str,
    properties: list[str] | None = None,
) -> dict[str, Any]:
    """Get a single HubSpot forecast by its ID (read-only).

    Args:
        object_id: The ID of the forecast to retrieve.
        properties: List of property names to include in the response.

    Returns:
        The forecast record.
    """
    params: dict[str, Any] = {}
    if properties:
        params["properties"] = ",".join(properties)
    try:
        client = get_client()
        return await client.get(f"/crm/objects/v3/forecasts/{object_id}", params=params)  # type: ignore[return-value]
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Forecast Types (read-only, separate settings path)
# ---------------------------------------------------------------------------

@mcp.tool()
async def hubspot_forecast_types_list() -> dict[str, Any]:
    """List all HubSpot forecast types (read-only).

    Forecast types define the configuration for different forecasting models,
    including the amount property, date property, and deal-split settings.

    Returns:
        List of forecast type configurations.
    """
    try:
        client = get_client()
        return await client.get("/forecast-settings/v3/forecast-types")  # type: ignore[return-value]
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forecast_types_get(
    forecast_type_id: str,
) -> dict[str, Any]:
    """Get a single HubSpot forecast type by its ID (read-only).

    Returns the forecast type configuration including amount property,
    date property, deal-split properties, and more.

    Args:
        forecast_type_id: The ID of the forecast type to retrieve.

    Returns:
        The forecast type configuration.
    """
    try:
        client = get_client()
        return await client.get(
            f"/forecast-settings/v3/forecast-types/{forecast_type_id}"
        )  # type: ignore[return-value]
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
