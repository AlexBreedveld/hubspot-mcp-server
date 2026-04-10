"""CMS tools for the HubSpot MCP Server.

Covers Content Audit, Pages (Landing + Site), URL Mappings, URL Redirects,
Blog Authors, Blog Posts, Blog Tags, Blog Settings, HubDB (Tables + Rows),
Site Search, Source Code, and Domains.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# Content Audit
# ---------------------------------------------------------------------------

_AUDIT_BASE = "/cms/audit-logs/2026-03"


@mcp.tool()
async def hubspot_cms_audit_logs_list(
    after: str | None = None,
    before: str | None = None,
    eventType: str | None = None,
    limit: int | None = None,
    objectId: str | None = None,
    objectType: str | None = None,
    sort: str | None = None,
    userId: str | None = None,
) -> dict[str, Any]:
    """List CMS content audit logs.

    Args:
        after: Pagination cursor or timestamp to fetch logs after.
        before: Timestamp to fetch logs before.
        eventType: Filter by event type.
        limit: Maximum number of results to return.
        objectId: Filter by the ID of the audited object.
        objectType: Filter by the type of the audited object.
        sort: Sort order for results.
        userId: Filter by the user who performed the action.
    """
    params: dict[str, Any] = {}
    if after is not None:
        params["after"] = after
    if before is not None:
        params["before"] = before
    if eventType is not None:
        params["eventType"] = eventType
    if limit is not None:
        params["limit"] = limit
    if objectId is not None:
        params["objectId"] = objectId
    if objectType is not None:
        params["objectType"] = objectType
    if sort is not None:
        params["sort"] = sort
    if userId is not None:
        params["userId"] = userId
    try:
        client = get_client()
        return await client.get(_AUDIT_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_cms_audit_logs_export(
    email: str,
    format: str,
    type: str,
    portalId: int,
    recipientUserIds: list[int] | None = None,
    filters: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Export CMS content audit logs.

    Args:
        email: Email address to send the export to.
        format: Export file format — CSV, XLSX, or XLS.
        type: Type of audit log export.
        portalId: HubSpot portal (account) ID.
        recipientUserIds: Additional user IDs to receive the export.
        filters: Optional filters to narrow the export.
    """
    body: dict[str, Any] = {
        "email": email,
        "format": format,
        "type": type,
        "portalId": portalId,
    }
    if recipientUserIds is not None:
        body["recipientUserIds"] = recipientUserIds
    if filters is not None:
        body["filters"] = filters
    try:
        client = get_client()
        return await client.post(f"{_AUDIT_BASE}/export", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Pages — Landing Pages & Site Pages (factory pattern)
# ---------------------------------------------------------------------------

_PAGES_BASE = "/cms/pages/2026-03"


def _register_page_tools(page_type: str, label: str) -> None:
    """Register CRUD, draft, schedule, and clone tools for a page type."""

    base = f"{_PAGES_BASE}/{page_type}"

    # -- list ---------------------------------------------------------------
    async def _list(
        limit: int | None = None,
        after: str | None = None,
        sort: list[str] | None = None,
        archived: bool | None = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {}
        if limit is not None:
            params["limit"] = limit
        if after is not None:
            params["after"] = after
        if sort is not None:
            params["sort"] = ",".join(sort)
        if archived is not None:
            params["archived"] = archived
        try:
            client = get_client()
            return await client.get(base, params=params or None)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _list.__name__ = f"hubspot_cms_{page_type}_list"
    _list.__qualname__ = _list.__name__
    _list.__doc__ = (
        f"List {label} with optional pagination and filtering.\n\n"
        "Args:\n"
        f"    limit: Maximum number of {label} to return.\n"
        "    after: Pagination cursor from a previous response.\n"
        "    sort: List of property names to sort by.\n"
        f"    archived: Whether to include archived {label}."
    )
    mcp.tool()(_list)

    # -- get ----------------------------------------------------------------
    async def _get(objectId: str) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.get(f"{base}/{objectId}")
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _get.__name__ = f"hubspot_cms_{page_type}_get"
    _get.__qualname__ = _get.__name__
    _get.__doc__ = (
        f"Get a single {label.rstrip('s')} by ID.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID."
    )
    mcp.tool()(_get)

    # -- create -------------------------------------------------------------
    async def _create(
        name: str,
        contentGroupId: str | None = None,
        slug: str | None = None,
        state: str | None = None,
        templatePath: str | None = None,
        title: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {"name": name}
        if contentGroupId is not None:
            payload["contentGroupId"] = contentGroupId
        if slug is not None:
            payload["slug"] = slug
        if state is not None:
            payload["state"] = state
        if templatePath is not None:
            payload["templatePath"] = templatePath
        if title is not None:
            payload["title"] = title
        if body is not None:
            payload.update(body)
        try:
            client = get_client()
            return await client.post(base, json=payload)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _create.__name__ = f"hubspot_cms_{page_type}_create"
    _create.__qualname__ = _create.__name__
    _create.__doc__ = (
        f"Create a new {label.rstrip('s')}.\n\n"
        "Args:\n"
        f"    name: Internal name of the {label.rstrip('s')}.\n"
        "    contentGroupId: Content group (folder) ID.\n"
        "    slug: URL slug.\n"
        "    state: Initial state (e.g. DRAFT, PUBLISHED).\n"
        "    templatePath: Path to the template.\n"
        "    title: Page title.\n"
        "    body: Additional properties to set on the page."
    )
    mcp.tool()(_create)

    # -- update -------------------------------------------------------------
    async def _update(
        objectId: str,
        body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.patch(f"{base}/{objectId}", json=body or {})
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _update.__name__ = f"hubspot_cms_{page_type}_update"
    _update.__qualname__ = _update.__name__
    _update.__doc__ = (
        f"Update a {label.rstrip('s')} by ID.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID.\n"
        "    body: Dict of properties to update."
    )
    mcp.tool()(_update)

    # -- delete -------------------------------------------------------------
    async def _delete(objectId: str) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.delete(f"{base}/{objectId}")
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _delete.__name__ = f"hubspot_cms_{page_type}_delete"
    _delete.__qualname__ = _delete.__name__
    _delete.__doc__ = (
        f"Delete (archive) a {label.rstrip('s')} by ID.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID."
    )
    mcp.tool()(_delete)

    # -- get draft ----------------------------------------------------------
    async def _get_draft(objectId: str) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.get(f"{base}/{objectId}/draft")
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _get_draft.__name__ = f"hubspot_cms_{page_type}_get_draft"
    _get_draft.__qualname__ = _get_draft.__name__
    _get_draft.__doc__ = (
        f"Get the draft version of a {label.rstrip('s')}.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID."
    )
    mcp.tool()(_get_draft)

    # -- update draft -------------------------------------------------------
    async def _update_draft(
        objectId: str,
        body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.patch(
                f"{base}/{objectId}/draft", json=body or {}
            )
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _update_draft.__name__ = f"hubspot_cms_{page_type}_update_draft"
    _update_draft.__qualname__ = _update_draft.__name__
    _update_draft.__doc__ = (
        f"Update the draft version of a {label.rstrip('s')}.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID.\n"
        "    body: Dict of properties to update on the draft."
    )
    mcp.tool()(_update_draft)

    # -- push live ----------------------------------------------------------
    async def _push_live(objectId: str) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.post(f"{base}/{objectId}/draft/push-live")
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _push_live.__name__ = f"hubspot_cms_{page_type}_push_live"
    _push_live.__qualname__ = _push_live.__name__
    _push_live.__doc__ = (
        f"Publish the draft of a {label.rstrip('s')} to live.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID."
    )
    mcp.tool()(_push_live)

    # -- reset draft --------------------------------------------------------
    async def _reset_draft(objectId: str) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.post(f"{base}/{objectId}/draft/reset")
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _reset_draft.__name__ = f"hubspot_cms_{page_type}_reset_draft"
    _reset_draft.__qualname__ = _reset_draft.__name__
    _reset_draft.__doc__ = (
        f"Reset the draft of a {label.rstrip('s')} to the live version.\n\n"
        "Args:\n"
        f"    objectId: The {label.rstrip('s')} ID."
    )
    mcp.tool()(_reset_draft)

    # -- schedule -----------------------------------------------------------
    async def _schedule(
        id: str,
        publishDate: str,
    ) -> dict[str, Any]:
        try:
            client = get_client()
            return await client.post(
                f"{base}/schedule",
                json={"id": id, "publishDate": publishDate},
            )
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _schedule.__name__ = f"hubspot_cms_{page_type}_schedule"
    _schedule.__qualname__ = _schedule.__name__
    _schedule.__doc__ = (
        f"Schedule a {label.rstrip('s')} for future publication.\n\n"
        "Args:\n"
        f"    id: The {label.rstrip('s')} ID.\n"
        "    publishDate: ISO-8601 date-time for publication."
    )
    mcp.tool()(_schedule)

    # -- clone --------------------------------------------------------------
    async def _clone(
        id: str,
        cloneName: str | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {"id": id}
        if cloneName is not None:
            payload["cloneName"] = cloneName
        try:
            client = get_client()
            return await client.post(f"{base}/clone", json=payload)
        except HubSpotError as e:
            return {"error": str(e), "status_code": e.status_code}

    _clone.__name__ = f"hubspot_cms_{page_type}_clone"
    _clone.__qualname__ = _clone.__name__
    _clone.__doc__ = (
        f"Clone a {label.rstrip('s')}.\n\n"
        "Args:\n"
        f"    id: The {label.rstrip('s')} ID to clone.\n"
        "    cloneName: Name for the cloned page (optional)."
    )
    mcp.tool()(_clone)


# Register for both page types
_register_page_tools("landing_pages", "landing pages")
_register_page_tools("site_pages", "site pages")


# ---------------------------------------------------------------------------
# URL Mappings
# ---------------------------------------------------------------------------

_URL_MAPPINGS_BASE = "/url-mappings/2026-03/url-mappings"


@mcp.tool()
async def hubspot_url_mappings_list(
    limit: int | None = None,
    after: str | None = None,
    sort: str | None = None,
) -> dict[str, Any]:
    """List URL mappings.

    Args:
        limit: Maximum number of results to return.
        after: Pagination cursor.
        sort: Sort order for results.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = sort
    try:
        client = get_client()
        return await client.get(_URL_MAPPINGS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_mappings_get(id: str) -> dict[str, Any]:
    """Get a single URL mapping by ID.

    Args:
        id: The URL mapping ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_URL_MAPPINGS_BASE}/{id}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_mappings_create(
    routePrefix: str | None = None,
    destination: str | None = None,
    redirectStyle: int | None = None,
    isMatchFullUrl: bool | None = None,
    isMatchQueryString: bool | None = None,
    isPattern: bool | None = None,
    precedence: int | None = None,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a URL mapping.

    Args:
        routePrefix: Source URL pattern.
        destination: Destination URL.
        redirectStyle: HTTP redirect status code (e.g. 301, 302).
        isMatchFullUrl: Whether to match the full URL including query string.
        isMatchQueryString: Whether to match the query string.
        isPattern: Whether routePrefix is a regex pattern.
        precedence: Priority of this mapping (lower = higher priority).
        body: Additional properties to set on the mapping.
    """
    payload: dict[str, Any] = {}
    if routePrefix is not None:
        payload["routePrefix"] = routePrefix
    if destination is not None:
        payload["destination"] = destination
    if redirectStyle is not None:
        payload["redirectStyle"] = redirectStyle
    if isMatchFullUrl is not None:
        payload["isMatchFullUrl"] = isMatchFullUrl
    if isMatchQueryString is not None:
        payload["isMatchQueryString"] = isMatchQueryString
    if isPattern is not None:
        payload["isPattern"] = isPattern
    if precedence is not None:
        payload["precedence"] = precedence
    if body is not None:
        payload.update(body)
    try:
        client = get_client()
        return await client.post(_URL_MAPPINGS_BASE, json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_mappings_delete(id: str) -> dict[str, Any]:
    """Delete a URL mapping by ID.

    Args:
        id: The URL mapping ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_URL_MAPPINGS_BASE}/{id}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# URL Redirects
# ---------------------------------------------------------------------------

_URL_REDIRECTS_BASE = "/cms/url-redirects/2026-03"


@mcp.tool()
async def hubspot_url_redirects_list(
    limit: int | None = None,
    after: str | None = None,
    sort: str | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List URL redirects.

    Args:
        limit: Maximum number of results to return.
        after: Pagination cursor.
        sort: Sort order for results.
        archived: Whether to include archived redirects.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = sort
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(_URL_REDIRECTS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_redirects_get(urlRedirectId: str) -> dict[str, Any]:
    """Get a single URL redirect by ID.

    Args:
        urlRedirectId: The URL redirect ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_URL_REDIRECTS_BASE}/{urlRedirectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_redirects_create(
    routePrefix: str,
    destination: str,
    redirectStyle: int,
    isMatchFullUrl: bool | None = None,
    isMatchQueryString: bool | None = None,
    isPattern: bool | None = None,
    precedence: int | None = None,
) -> dict[str, Any]:
    """Create a URL redirect.

    Args:
        routePrefix: Source URL path to redirect from.
        destination: Destination URL to redirect to.
        redirectStyle: HTTP redirect status code (e.g. 301, 302).
        isMatchFullUrl: Whether to match the full URL.
        isMatchQueryString: Whether to match the query string.
        isPattern: Whether routePrefix is a regex pattern.
        precedence: Priority of this redirect (lower = higher priority).
    """
    body: dict[str, Any] = {
        "routePrefix": routePrefix,
        "destination": destination,
        "redirectStyle": redirectStyle,
    }
    if isMatchFullUrl is not None:
        body["isMatchFullUrl"] = isMatchFullUrl
    if isMatchQueryString is not None:
        body["isMatchQueryString"] = isMatchQueryString
    if isPattern is not None:
        body["isPattern"] = isPattern
    if precedence is not None:
        body["precedence"] = precedence
    try:
        client = get_client()
        return await client.post(_URL_REDIRECTS_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_redirects_update(
    urlRedirectId: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a URL redirect by ID.

    Args:
        urlRedirectId: The URL redirect ID.
        body: Dict of properties to update.
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_URL_REDIRECTS_BASE}/{urlRedirectId}", json=body or {}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_url_redirects_delete(urlRedirectId: str) -> dict[str, Any]:
    """Delete a URL redirect by ID.

    Args:
        urlRedirectId: The URL redirect ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_URL_REDIRECTS_BASE}/{urlRedirectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Blog Authors
# ---------------------------------------------------------------------------

_BLOG_AUTHORS_BASE = "/cms/blogs/2026-03/authors"


@mcp.tool()
async def hubspot_blog_authors_list(
    limit: int | None = None,
    after: str | None = None,
    sort: list[str] | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List blog authors.

    Args:
        limit: Maximum number of authors to return.
        after: Pagination cursor.
        sort: List of property names to sort by.
        archived: Whether to include archived authors.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = ",".join(sort)
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(_BLOG_AUTHORS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_authors_get(objectId: str) -> dict[str, Any]:
    """Get a blog author by ID.

    Args:
        objectId: The blog author ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_BLOG_AUTHORS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_authors_create(
    name: str | None = None,
    fullName: str | None = None,
    email: str | None = None,
    slug: str | None = None,
    bio: str | None = None,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a blog author.

    Args:
        name: Display name for the author.
        fullName: Full name of the author.
        email: Email address.
        slug: URL slug.
        bio: Author biography.
        body: Additional properties to set on the author.
    """
    payload: dict[str, Any] = {}
    if name is not None:
        payload["name"] = name
    if fullName is not None:
        payload["fullName"] = fullName
    if email is not None:
        payload["email"] = email
    if slug is not None:
        payload["slug"] = slug
    if bio is not None:
        payload["bio"] = bio
    if body is not None:
        payload.update(body)
    try:
        client = get_client()
        return await client.post(_BLOG_AUTHORS_BASE, json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_authors_update(
    objectId: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a blog author by ID.

    Args:
        objectId: The blog author ID.
        body: Dict of properties to update.
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_BLOG_AUTHORS_BASE}/{objectId}", json=body or {}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_authors_delete(objectId: str) -> dict[str, Any]:
    """Delete a blog author by ID.

    Args:
        objectId: The blog author ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_BLOG_AUTHORS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Blog Posts
# ---------------------------------------------------------------------------

_BLOG_POSTS_BASE = "/cms/blogs/2026-03/posts"


@mcp.tool()
async def hubspot_blog_posts_list(
    limit: int | None = None,
    after: str | None = None,
    sort: list[str] | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List blog posts.

    Args:
        limit: Maximum number of posts to return.
        after: Pagination cursor.
        sort: List of property names to sort by.
        archived: Whether to include archived posts.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = ",".join(sort)
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(_BLOG_POSTS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_get(objectId: str) -> dict[str, Any]:
    """Get a blog post by ID.

    Args:
        objectId: The blog post ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_BLOG_POSTS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_create(
    name: str | None = None,
    contentGroupId: str | None = None,
    slug: str | None = None,
    state: str | None = None,
    blogAuthorId: str | None = None,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a blog post.

    Args:
        name: Internal name of the blog post.
        contentGroupId: Blog (content group) ID.
        slug: URL slug.
        state: Initial state (e.g. DRAFT, PUBLISHED).
        blogAuthorId: ID of the blog author.
        body: Additional properties to set on the post.
    """
    payload: dict[str, Any] = {}
    if name is not None:
        payload["name"] = name
    if contentGroupId is not None:
        payload["contentGroupId"] = contentGroupId
    if slug is not None:
        payload["slug"] = slug
    if state is not None:
        payload["state"] = state
    if blogAuthorId is not None:
        payload["blogAuthorId"] = blogAuthorId
    if body is not None:
        payload.update(body)
    try:
        client = get_client()
        return await client.post(_BLOG_POSTS_BASE, json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_update(
    objectId: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a blog post by ID.

    Args:
        objectId: The blog post ID.
        body: Dict of properties to update.
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_BLOG_POSTS_BASE}/{objectId}", json=body or {}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_delete(objectId: str) -> dict[str, Any]:
    """Delete a blog post by ID.

    Args:
        objectId: The blog post ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_BLOG_POSTS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_get_draft(objectId: str) -> dict[str, Any]:
    """Get the draft version of a blog post.

    Args:
        objectId: The blog post ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_BLOG_POSTS_BASE}/{objectId}/draft")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_push_live(objectId: str) -> dict[str, Any]:
    """Publish the draft of a blog post to live.

    Args:
        objectId: The blog post ID.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_BLOG_POSTS_BASE}/{objectId}/draft/push-live"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_schedule(
    id: str,
    publishDate: str,
) -> dict[str, Any]:
    """Schedule a blog post for future publication.

    Args:
        id: The blog post ID.
        publishDate: ISO-8601 date-time for publication.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_BLOG_POSTS_BASE}/schedule",
            json={"id": id, "publishDate": publishDate},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_posts_clone(
    id: str,
    cloneName: str | None = None,
) -> dict[str, Any]:
    """Clone a blog post.

    Args:
        id: The blog post ID to clone.
        cloneName: Name for the cloned post (optional).
    """
    payload: dict[str, Any] = {"id": id}
    if cloneName is not None:
        payload["cloneName"] = cloneName
    try:
        client = get_client()
        return await client.post(f"{_BLOG_POSTS_BASE}/clone", json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Blog Tags
# ---------------------------------------------------------------------------

_BLOG_TAGS_BASE = "/cms/blogs/2026-03/tags"


@mcp.tool()
async def hubspot_blog_tags_list(
    limit: int | None = None,
    after: str | None = None,
    sort: list[str] | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List blog tags.

    Args:
        limit: Maximum number of tags to return.
        after: Pagination cursor.
        sort: List of property names to sort by.
        archived: Whether to include archived tags.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = ",".join(sort)
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(_BLOG_TAGS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_tags_get(objectId: str) -> dict[str, Any]:
    """Get a blog tag by ID.

    Args:
        objectId: The blog tag ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_BLOG_TAGS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_tags_create(
    name: str,
    slug: str | None = None,
    language: str | None = None,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a blog tag.

    Args:
        name: Tag name.
        slug: URL slug.
        language: Language code for the tag.
        body: Additional properties to set on the tag.
    """
    payload: dict[str, Any] = {"name": name}
    if slug is not None:
        payload["slug"] = slug
    if language is not None:
        payload["language"] = language
    if body is not None:
        payload.update(body)
    try:
        client = get_client()
        return await client.post(_BLOG_TAGS_BASE, json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_tags_update(
    objectId: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a blog tag by ID.

    Args:
        objectId: The blog tag ID.
        body: Dict of properties to update.
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_BLOG_TAGS_BASE}/{objectId}", json=body or {}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_tags_delete(objectId: str) -> dict[str, Any]:
    """Delete a blog tag by ID.

    Args:
        objectId: The blog tag ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_BLOG_TAGS_BASE}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Blog Settings (read-only)
# ---------------------------------------------------------------------------

_BLOG_SETTINGS_BASE = "/cms/blog-settings/2026-03/settings"


@mcp.tool()
async def hubspot_blog_settings_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict[str, Any]:
    """List blog settings (read-only).

    Returns configuration for all blogs in the portal.

    Args:
        limit: Maximum number of results to return.
        after: Pagination cursor.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        client = get_client()
        return await client.get(_BLOG_SETTINGS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_blog_settings_get(blogId: str) -> dict[str, Any]:
    """Get settings for a specific blog (read-only).

    Args:
        blogId: The blog ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_BLOG_SETTINGS_BASE}/{blogId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# HubDB Tables
# ---------------------------------------------------------------------------

_HUBDB_BASE = "/cms/hubdb/2026-03"


@mcp.tool()
async def hubspot_hubdb_tables_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict[str, Any]:
    """List published HubDB tables.

    Args:
        limit: Maximum number of tables to return.
        after: Pagination cursor.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        client = get_client()
        return await client.get(f"{_HUBDB_BASE}/tables", params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_get(tableIdOrName: str) -> dict[str, Any]:
    """Get a published HubDB table by ID or name.

    Args:
        tableIdOrName: The table ID or name.
    """
    try:
        client = get_client()
        return await client.get(f"{_HUBDB_BASE}/tables/{tableIdOrName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_create(
    name: str,
    label: str,
    columns: list[dict[str, Any]] | None = None,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a new HubDB table.

    Args:
        name: Internal name for the table.
        label: Display label for the table.
        columns: List of column definitions.
        body: Additional table properties.
    """
    payload: dict[str, Any] = {"name": name, "label": label}
    if columns is not None:
        payload["columns"] = columns
    if body is not None:
        payload.update(body)
    try:
        client = get_client()
        return await client.post(f"{_HUBDB_BASE}/tables", json=payload)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_update(
    tableIdOrName: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update the draft of a HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        body: Dict of properties to update on the draft table.
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/draft", json=body or {}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_publish(
    tableIdOrName: str,
) -> dict[str, Any]:
    """Publish a HubDB table draft so it becomes live.

    Args:
        tableIdOrName: The table ID or name.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/draft/publish"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_unpublish(
    tableIdOrName: str,
) -> dict[str, Any]:
    """Unpublish a HubDB table (remove from live).

    Args:
        tableIdOrName: The table ID or name.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/unpublish"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_tables_delete(tableIdOrName: str) -> dict[str, Any]:
    """Delete (archive) a HubDB table.

    Args:
        tableIdOrName: The table ID or name.
    """
    try:
        client = get_client()
        return await client.delete(f"{_HUBDB_BASE}/tables/{tableIdOrName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# -- HubDB Rows ------------------------------------------------------------


@mcp.tool()
async def hubspot_hubdb_rows_list(
    tableIdOrName: str,
    limit: int | None = None,
    after: str | None = None,
) -> dict[str, Any]:
    """List rows in a published HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        limit: Maximum number of rows to return.
        after: Pagination cursor.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        client = get_client()
        return await client.get(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/rows",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_rows_get(
    tableIdOrName: str,
    rowId: str,
) -> dict[str, Any]:
    """Get a single row from a published HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        rowId: The row ID.
    """
    try:
        client = get_client()
        return await client.get(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/rows/{rowId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_rows_create(
    tableIdOrName: str,
    values: dict[str, Any],
    name: str | None = None,
    path: str | None = None,
) -> dict[str, Any]:
    """Add a row to a HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        values: Column values for the row (column name/ID → value).
        name: Optional display name for the row.
        path: Optional URL path for dynamic pages.
    """
    body: dict[str, Any] = {"values": values}
    if name is not None:
        body["name"] = name
    if path is not None:
        body["path"] = path
    try:
        client = get_client()
        return await client.post(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/rows", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_rows_update(
    tableIdOrName: str,
    rowId: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a draft row in a HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        rowId: The row ID.
        body: Dict of row properties to update (e.g. values, name, path).
    """
    try:
        client = get_client()
        return await client.patch(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/rows/{rowId}/draft",
            json=body or {},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_hubdb_rows_delete(
    tableIdOrName: str,
    rowId: str,
) -> dict[str, Any]:
    """Delete a draft row from a HubDB table.

    Args:
        tableIdOrName: The table ID or name.
        rowId: The row ID.
    """
    try:
        client = get_client()
        return await client.delete(
            f"{_HUBDB_BASE}/tables/{tableIdOrName}/rows/{rowId}/draft"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Site Search
# ---------------------------------------------------------------------------

_SITE_SEARCH_BASE = "/cms/site-search/2026-03"


@mcp.tool()
async def hubspot_site_search(
    q: str | None = None,
    limit: int | None = None,
    offset: int | None = None,
    type: str | None = None,
    domain: str | None = None,
    language: str | None = None,
) -> dict[str, Any]:
    """Search your HubSpot site content.

    Args:
        q: Search query string.
        limit: Maximum number of results to return.
        offset: Offset for pagination.
        type: Filter by content type.
        domain: Filter by domain.
        language: Filter by language code.
    """
    params: dict[str, Any] = {}
    if q is not None:
        params["q"] = q
    if limit is not None:
        params["limit"] = limit
    if offset is not None:
        params["offset"] = offset
    if type is not None:
        params["type"] = type
    if domain is not None:
        params["domain"] = domain
    if language is not None:
        params["language"] = language
    try:
        client = get_client()
        return await client.get(
            f"{_SITE_SEARCH_BASE}/search", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_site_search_indexed_data(
    contentId: str,
) -> dict[str, Any]:
    """Get indexed data for a specific content item.

    Args:
        contentId: The content item ID.
    """
    try:
        client = get_client()
        return await client.get(
            f"{_SITE_SEARCH_BASE}/indexed-data/{contentId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Source Code
# ---------------------------------------------------------------------------

_SOURCE_CODE_BASE = "/cms/source-code/2026-03"


@mcp.tool()
async def hubspot_source_code_get(
    environment: str,
    path: str,
) -> dict[str, Any]:
    """Download a file from the CMS source code file system.

    Args:
        environment: The environment — ``draft`` or ``published``.
        path: Path to the file in the CMS file system.
    """
    try:
        client = get_client()
        return await client.get(
            f"{_SOURCE_CODE_BASE}/{environment}/content/{path}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_source_code_upsert(
    environment: str,
    path: str,
    content: str,
) -> dict[str, Any]:
    """Create or update a file in the CMS source code file system.

    Args:
        environment: The environment — ``draft`` or ``published``.
        path: Path to the file in the CMS file system.
        content: Raw file content to upload.
    """
    try:
        client = get_client()
        return await client.put(
            f"{_SOURCE_CODE_BASE}/{environment}/content/{path}",
            json={"content": content},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_source_code_delete(
    environment: str,
    path: str,
) -> dict[str, Any]:
    """Delete a file from the CMS source code file system.

    Args:
        environment: The environment — ``draft`` or ``published``.
        path: Path to the file in the CMS file system.
    """
    try:
        client = get_client()
        return await client.delete(
            f"{_SOURCE_CODE_BASE}/{environment}/content/{path}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_source_code_metadata(
    environment: str,
    path: str,
) -> dict[str, Any]:
    """Get metadata for a file or folder in the CMS source code file system.

    Args:
        environment: The environment — ``draft`` or ``published``.
        path: Path to the file or folder.
    """
    try:
        client = get_client()
        return await client.get(
            f"{_SOURCE_CODE_BASE}/{environment}/metadata/{path}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Domains (read-only)
# ---------------------------------------------------------------------------

_DOMAINS_BASE = "/cms/domains/2026-03"


@mcp.tool()
async def hubspot_domains_list(
    limit: int | None = None,
    after: str | None = None,
    archived: bool | None = None,
) -> dict[str, Any]:
    """List domains connected to the HubSpot portal (read-only).

    Args:
        limit: Maximum number of domains to return.
        after: Pagination cursor.
        archived: Whether to include archived domains.
    """
    params: dict[str, Any] = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if archived is not None:
        params["archived"] = archived
    try:
        client = get_client()
        return await client.get(_DOMAINS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_domains_get(domainId: str) -> dict[str, Any]:
    """Get a single domain by ID (read-only).

    Args:
        domainId: The domain ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_DOMAINS_BASE}/{domainId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
