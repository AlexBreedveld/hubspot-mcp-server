"""CRM Imports, Exports, and Limits Tracking tool module for the HubSpot MCP Server.

Registers tools for managing CRM data imports (list / get / cancel / errors),
async exports, and account limits tracking.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_IMPORTS_BASE = "/crm/imports/v3/imports"
_EXPORTS_BASE = "/crm/exports/2026-03/export"
_LIMITS_BASE = "/crm/limits-tracking/2026-03"


# ---------------------------------------------------------------------------
# Imports
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_imports_list(
    after: str | None = None,
    before: str | None = None,
    limit: int | None = None,
) -> dict:
    """List all CRM data imports.

    Args:
        after: Pagination cursor — return imports after this cursor
        before: Pagination cursor — return imports before this cursor
        limit: Maximum number of imports to return

    Returns:
        dict with 'results' array of import objects and paging information
    """
    client = get_client()
    params: dict = {}
    if after is not None:
        params["after"] = after
    if before is not None:
        params["before"] = before
    if limit is not None:
        params["limit"] = limit
    try:
        return await client.get(_IMPORTS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_imports_get(importId: str) -> dict:
    """Get details about a specific CRM import.

    Args:
        importId: The ID of the import to retrieve

    Returns:
        dict with import details including state (STARTED, PROCESSING, DONE,
        FAILED, CANCELED, DEFERRED), metadata, counters, and timestamps
    """
    client = get_client()
    try:
        return await client.get(f"{_IMPORTS_BASE}/{importId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_imports_cancel(importId: str) -> dict:
    """Cancel an in-progress CRM import.

    Args:
        importId: The ID of the import to cancel

    Returns:
        dict with the updated import object showing CANCELED state
    """
    client = get_client()
    try:
        return await client.post(f"{_IMPORTS_BASE}/{importId}/cancel")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_imports_errors(importId: str) -> dict:
    """Get line-level errors from a CRM import.

    Returns details about rows that failed to import, including the file URI,
    line number, and row data for each error.

    Args:
        importId: The ID of the import to get errors for

    Returns:
        dict with 'results' array of error objects containing lineNumber,
        fileUri, and rowData
    """
    client = get_client()
    try:
        return await client.get(f"{_IMPORTS_BASE}/{importId}/errors")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_imports_info() -> dict:
    """Get information about how to start a CRM data import.

    Starting a CRM import requires a multipart/form-data file upload, which
    cannot be performed through this MCP tool. This tool explains the required
    steps and file format.

    Returns:
        dict with instructions on how to perform a CRM import
    """
    return {
        "info": (
            "Starting a CRM import requires a multipart/form-data file upload "
            "with both the data file (CSV/XLSX/XLS) and an importRequest JSON "
            "configuration. This cannot be done through the MCP tool interface.\n\n"
            "To start an import, either:\n"
            "1. Use the HubSpot UI: Settings > Import & Export > Import\n"
            "2. Use a direct API call with multipart/form-data\n\n"
            "Import file requirements:\n"
            "- Supported formats: CSV, XLSX, XLS\n"
            "- Must include column headers in the first row\n"
            "- The importRequest JSON must specify column mappings, "
            "object type, and import operations\n\n"
            "You can use hubspot_imports_list to check existing imports, "
            "hubspot_imports_get to monitor an import's progress, "
            "hubspot_imports_errors to see row-level failures, and "
            "hubspot_imports_cancel to stop an in-progress import."
        )
    }


# ---------------------------------------------------------------------------
# Exports
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_exports_start(
    exportName: str,
    exportType: str,
    format: str,
    objectType: str,
    objectProperties: list[str] | None = None,
    associatedObjectType: str | None = None,
    language: str | None = None,
) -> dict:
    """Start an async CRM data export.

    Initiates an export job that runs asynchronously. Use hubspot_exports_status
    to poll for completion and retrieve the download link.

    Args:
        exportName: Human-readable name for the export
        exportType: Type of export — LIST (export a list), VIEW (export a
            saved view), or OBJECT (export all records of an object type)
        format: Output file format — XLSX, CSV, or XLS
        objectType: CRM object type to export (e.g. "contacts", "companies",
            "deals")
        objectProperties: Specific property names to include in the export.
            If omitted, default properties are included.
        associatedObjectType: Include properties from an associated object
            type in the export
        language: Language for property labels in the export file

    Returns:
        dict with 'id' (taskId) for use with hubspot_exports_status, and
        'links' for status polling
    """
    client = get_client()
    body: dict = {
        "exportName": exportName,
        "exportType": exportType,
        "format": format,
        "objectType": objectType,
    }
    if objectProperties is not None:
        body["objectProperties"] = objectProperties
    if associatedObjectType is not None:
        body["associatedObjectType"] = associatedObjectType
    if language is not None:
        body["language"] = language
    try:
        return await client.post(f"{_EXPORTS_BASE}/async", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_exports_status(taskId: str) -> dict:
    """Check the status of an async CRM export.

    Poll this endpoint until the status is COMPLETE (download link available)
    or FAILED.

    Args:
        taskId: The task ID returned by hubspot_exports_start

    Returns:
        dict with 'status' (PENDING, PROCESSING, COMPLETE, or FAILED),
        timestamps, and a download link in 'links' when COMPLETE
    """
    client = get_client()
    try:
        return await client.get(
            f"{_EXPORTS_BASE}/async/tasks/{taskId}/status"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Limits Tracking
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_limits_list() -> dict:
    """List all available CRM limit categories.

    Returns the limit categories that can be queried for usage information,
    such as TOTAL_RECORDS, PROPERTIES_PER_RECORD, etc.

    Returns:
        dict with 'categories' array of available limit category names
    """
    client = get_client()
    try:
        return await client.get(f"{_LIMITS_BASE}/categories")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_limits_get(limitCategory: str, objectType: str) -> dict:
    """Get CRM usage limits for a specific category and object type.

    Args:
        limitCategory: The limit category to check (e.g. "TOTAL_RECORDS",
            "PROPERTIES_PER_RECORD"). Use hubspot_limits_list to see
            available categories.
        objectType: The CRM object type to check limits for (e.g.
            "contacts", "companies", "deals")

    Returns:
        dict with currentUsage, maxUsage, limitRemaining, limitCategory,
        objectType, limitType, and resetsAt timestamp
    """
    client = get_client()
    try:
        return await client.get(f"{_LIMITS_BASE}/{limitCategory}/{objectType}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
