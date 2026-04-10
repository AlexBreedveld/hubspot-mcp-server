"""Files and Scheduler tools — File management, import, and meeting links.

Registers MCP tools for:
- Files API — list/search, get, signed URL, delete, import from URL
- Scheduler Meetings — meeting scheduling links (booking pages)
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# Files — /files/2026-03/files
# ---------------------------------------------------------------------------
_FILES = "/files/2026-03/files"


@mcp.tool()
async def hubspot_files_list(
    after: str | None = None,
    limit: int = 10,
    sort: str | None = None,
    name: str | None = None,
    type: str | None = None,
    folderId: str | None = None,
) -> dict:
    """List or search files in the HubSpot file manager.

    Args:
        after: Pagination cursor from previous response, optional
        limit: Max files to return (default 10)
        sort: Sort order (e.g. 'createdAt', '-createdAt'), optional
        name: Filter files by name (partial match), optional
        type: Filter by file type/extension, optional
        folderId: Filter by folder ID, optional

    Returns:
        dict with 'results' list of file objects and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    if sort:
        params["sort"] = sort
    if name:
        params["name"] = name
    if type:
        params["type"] = type
    if folderId:
        params["folderId"] = folderId
    try:
        return await client.get(f"{_FILES}/search", params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_files_get(
    fileId: str,
) -> dict:
    """Get file metadata by ID.

    Args:
        fileId: The file ID

    Returns:
        dict with file metadata (name, extension, size, access, url, etc.)
    """
    client = get_client()
    try:
        return await client.get(f"{_FILES}/{fileId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_files_get_signed_url(
    fileId: str,
) -> dict:
    """Get a temporary signed URL for accessing a private file.

    Args:
        fileId: The file ID

    Returns:
        dict with 'url' (temporary signed URL), 'expiresAt', 'name', 'extension', etc.
    """
    client = get_client()
    try:
        return await client.get(f"{_FILES}/{fileId}/signed-url")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_files_delete(
    fileId: str,
) -> dict:
    """Delete a file by ID.

    Args:
        fileId: The file ID
    """
    client = get_client()
    try:
        await client.delete(f"{_FILES}/{fileId}")
        return {"deleted": True, "fileId": fileId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_files_import_from_url(
    url: str,
    access: str,
    folderPath: str | None = None,
    name: str | None = None,
    overwrite: bool | None = None,
) -> dict:
    """Import a file from an external URL (async operation).

    Returns a task ID that can be used to check import status.

    Args:
        url: The external URL to import the file from
        access: File access level — PUBLIC_INDEXABLE, PUBLIC_NOT_INDEXABLE, or PRIVATE
        folderPath: Folder path to import into (e.g. '/my-folder'), optional
        name: File name override, optional
        overwrite: Whether to overwrite existing file with same name, optional

    Returns:
        dict with task ID and links for status checking
    """
    client = get_client()
    body: dict = {"url": url, "access": access}
    if folderPath:
        body["folderPath"] = folderPath
    if name:
        body["name"] = name
    if overwrite is not None:
        body["overwrite"] = overwrite
    try:
        return await client.post(f"{_FILES}/import-from-url/async", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Scheduler Meetings — /scheduler/2026-03/meetings/meeting-links
# ---------------------------------------------------------------------------
_MEETING_LINKS = "/scheduler/2026-03/meetings/meeting-links"


@mcp.tool()
async def hubspot_meeting_links_list() -> dict:
    """List meeting scheduling links (booking pages).

    These are meeting scheduling pages, NOT CRM meeting engagements.
    CRM Meetings (engagements) API is at /crm/v3/objects/meetings.

    Returns:
        dict with 'results' list of meeting link objects and 'total' count
    """
    client = get_client()
    try:
        return await client.get(_MEETING_LINKS)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_meeting_links_get(
    slug: str,
    timezone: str | None = None,
) -> dict:
    """Get a specific meeting scheduling link by slug.

    Returns booking information for the meeting link, NOT a CRM meeting engagement.

    Args:
        slug: The meeting link slug (URL identifier)
        timezone: Timezone for availability display (e.g. 'America/New_York'), optional

    Returns:
        dict with meeting link settings, availability, branding metadata, etc.
    """
    client = get_client()
    params: dict = {}
    if timezone:
        params["timezone"] = timezone
    try:
        return await client.get(
            f"{_MEETING_LINKS}/book/{slug}",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
