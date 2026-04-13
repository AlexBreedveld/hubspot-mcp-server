"""Content tools — single unified proxy for all CMS + Marketing resources."""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# API base paths (exact match with cms.py / marketing.py)
# ---------------------------------------------------------------------------
_AUDIT = "/cms/audit-logs/2026-03"
_PAGES = "/cms/pages/2026-03"
_URL_MAPPINGS = "/url-mappings/2026-03/url-mappings"
_URL_REDIRECTS = "/cms/url-redirects/2026-03"
_BLOG_AUTHORS = "/cms/blogs/2026-03/authors"
_BLOG_POSTS = "/cms/blogs/2026-03/posts"
_BLOG_TAGS = "/cms/blogs/2026-03/tags"
_BLOG_SETTINGS = "/cms/blog-settings/2026-03/settings"
_HUBDB = "/cms/hubdb/2026-03"
_SITE_SEARCH = "/cms/site-search/2026-03"
_SOURCE_CODE = "/cms/source-code/2026-03"
_DOMAINS = "/cms/domains/2026-03"
_CAMPAIGNS = "/marketing/campaigns/2026-03"
_EMAILS = "/marketing/emails/2026-03"
_SINGLE_SEND = "/marketing/email-campaigns/2026-03/single-send"
_TRANSACTIONAL = "/marketing/transactional/2026-03"
_MKTG_EVENTS = "/marketing/marketing-events/2026-03"
_FORMS = "/marketing/forms/2026-09-beta"
_SUBS = "/communication-preferences/2026-03"

# Resource → base path for standard CRUD operations
_BASES: dict[str, str] = {
    "landing_pages": f"{_PAGES}/landing_pages",
    "site_pages": f"{_PAGES}/site_pages",
    "url_mappings": _URL_MAPPINGS,
    "url_redirects": _URL_REDIRECTS,
    "blog_authors": _BLOG_AUTHORS,
    "blog_posts": _BLOG_POSTS,
    "blog_tags": _BLOG_TAGS,
    "blog_settings": _BLOG_SETTINGS,
    "hubdb_tables": f"{_HUBDB}/tables",
    "domains": _DOMAINS,
    "campaigns": _CAMPAIGNS,
    "marketing_emails": _EMAILS,
    "marketing_events": _MKTG_EVENTS,
    "forms": _FORMS,
}

# Valid actions per resource
_ACTIONS: dict[str, set[str]] = {
    "audit_logs": {"list", "export"},
    "landing_pages": {
        "list", "get", "create", "update", "delete",
        "get_draft", "update_draft", "push_live", "reset_draft",
        "schedule", "clone",
    },
    "site_pages": {
        "list", "get", "create", "update", "delete",
        "get_draft", "update_draft", "push_live", "reset_draft",
        "schedule", "clone",
    },
    "url_mappings": {"list", "get", "create", "delete"},
    "url_redirects": {"list", "get", "create", "update", "delete"},
    "blog_authors": {"list", "get", "create", "update", "delete"},
    "blog_posts": {
        "list", "get", "create", "update", "delete",
        "get_draft", "push_live", "schedule", "clone",
    },
    "blog_tags": {"list", "get", "create", "update", "delete"},
    "blog_settings": {"list", "get"},
    "hubdb_tables": {
        "list", "get", "create", "update",
        "publish", "unpublish", "delete",
    },
    "hubdb_rows": {"list", "get", "create", "update", "delete"},
    "site_search": {"search", "indexed_data"},
    "source_code": {"get", "upsert", "delete", "metadata"},
    "domains": {"list", "get"},
    "campaigns": {
        "list", "get", "create", "update", "delete",
        "assets_list", "assets_add", "assets_remove", "batch_read",
    },
    "marketing_emails": {
        "list", "get", "create", "update", "delete",
        "push_live", "schedule", "clone",
    },
    "single_send": {"send"},
    "transactional": {
        "send", "smtp_tokens_list", "smtp_tokens_create",
        "smtp_tokens_get", "smtp_tokens_delete",
    },
    "marketing_events": {
        "list", "get", "create", "update", "delete",
        "search", "upsert", "attendance",
    },
    "forms": {"list", "get", "create", "update", "delete"},
    "subscriptions": {"list", "get_status", "update_status"},
}

# Resources with page-like draft/publish/schedule/clone workflows
_PAGE_LIKE = {"landing_pages", "site_pages", "blog_posts"}


def _err(msg: str) -> dict[str, Any]:
    return {"error": msg}


def _ok(result: Any) -> dict:
    """Ensure a dict is always returned (handles None from 204 responses)."""
    if result is None:
        return {"ok": True}
    if isinstance(result, list):
        return {"results": result}
    return result


# ---------------------------------------------------------------------------
# Main tool
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_content(
    resource: str,
    action: str,
    object_id: str | None = None,
    body: dict | None = None,
    limit: int | None = None,
    after: str | None = None,
    archived: bool | None = None,
    slug: str | None = None,
    campaign_guid: str | None = None,
    campaign_id: str | None = None,
    channel_account_id: str | None = None,
    url: str | None = None,
    form_type: str | None = None,
    event_id: str | None = None,
    external_account_id: str | None = None,
    external_event_id: str | None = None,
    publish_date: str | None = None,
) -> dict:
    """Unified CMS + Marketing content tool. Manages blogs, pages, campaigns, forms, events, and more.

Resources & actions:
  audit_logs: list, export
  landing_pages/site_pages: list, get, create, update, delete, get_draft, update_draft,
    push_live, reset_draft, schedule, clone
  url_mappings: list, get, create, delete
  url_redirects: list, get, create, update, delete
  blog_authors/blog_tags: list, get, create, update, delete
  blog_posts: list, get, create, update, delete, get_draft, push_live, schedule, clone
  blog_settings/domains: list, get (read-only)
  hubdb_tables: list, get, create, update, publish, unpublish, delete
  hubdb_rows: list, get, create, update, delete (object_id=tableId, body.rowId for row ops)
  site_search: search, indexed_data
  source_code: get, upsert, delete, metadata (body.environment + body.path required)
  campaigns: list, get, create, update, delete, assets_list, assets_add, assets_remove, batch_read
  marketing_emails: list, get, create, update, delete, push_live, schedule, clone
  single_send: send | transactional: send, smtp_tokens_list/create/get/delete
  marketing_events: list, get, create, update, delete, search, upsert, attendance
  forms: list, get, create, update, delete
  subscriptions: list, get_status, update_status

Params: object_id for get/update/delete. body for create/update payloads and complex
ops (full JSON request body). limit/after for pagination. publish_date for schedule.
campaign_id for campaigns. external_event_id + external_account_id for event upsert/attendance.
slug is merged into body for create. form_type sets body.formType for forms.

Examples:
  List posts: resource="blog_posts", action="list", limit=10
  Create campaign: resource="campaigns", action="create",
    body={"properties": {"hs_name": "Q1 Launch"}, "budgetItems": [...]}
  Schedule page: resource="landing_pages", action="schedule",
    object_id="123", publish_date="2025-03-01T10:00:00Z"
"""
    # -- Validate resource + action -----------------------------------------
    if resource not in _ACTIONS:
        return _err(
            f"Unknown resource '{resource}'. "
            f"Valid: {', '.join(sorted(_ACTIONS))}"
        )
    valid = _ACTIONS[resource]
    if action not in valid:
        return _err(
            f"Invalid action '{action}' for '{resource}'. "
            f"Valid: {', '.join(sorted(valid))}"
        )

    client = get_client()
    b: dict[str, Any] = dict(body) if body else {}

    # Merge convenience params
    if slug:
        b.setdefault("slug", slug)
    if form_type and resource == "forms":
        b.setdefault("formType", form_type)

    # Resolve effective object ID from alias params
    oid = object_id
    if resource == "campaigns":
        oid = campaign_id or campaign_guid or object_id
    elif resource == "marketing_events" and event_id:
        oid = event_id

    try:
        # ---------------------------------------------------------------
        # Special resources (no standard CRUD base path)
        # ---------------------------------------------------------------

        if resource == "audit_logs":
            return await _handle_audit_logs(client, action, b, limit, after)

        if resource == "hubdb_rows":
            return await _handle_hubdb_rows(
                client, action, oid, b, limit, after,
            )

        if resource == "site_search":
            return await _handle_site_search(client, action, oid, b, limit)

        if resource == "source_code":
            return await _handle_source_code(client, action, b)

        if resource == "single_send":
            return _ok(await client.post(_SINGLE_SEND, json=b))

        if resource == "transactional":
            return await _handle_transactional(client, action, oid, b)

        if resource == "subscriptions":
            return await _handle_subscriptions(client, action, b)

        # ---------------------------------------------------------------
        # Resources with a standard CRUD base path
        # ---------------------------------------------------------------
        base = _BASES[resource]

        # -- Campaign-specific extras --
        if resource == "campaigns" and action in (
            "assets_list", "assets_add", "assets_remove", "batch_read",
        ):
            return await _handle_campaign_extras(
                client, action, base, oid, b,
            )

        # -- Marketing-events create / search / upsert / attendance --
        if resource == "marketing_events":
            if action == "create":
                return _ok(await client.post(f"{base}/events", json=b))
            if action in ("search", "upsert", "attendance"):
                return await _handle_mktg_event_extras(
                    client, action, base, b,
                    external_event_id, external_account_id,
                )

        # -- Marketing-emails push_live / schedule / clone --
        if resource == "marketing_emails" and action in (
            "push_live", "schedule", "clone",
        ):
            return await _handle_email_extras(
                client, action, base, oid, b, publish_date,
            )

        # -- HubDB tables update (goes to /draft), publish, unpublish --
        if resource == "hubdb_tables" and action in (
            "update", "publish", "unpublish",
        ):
            if not oid:
                return _err("object_id required")
            if action == "update":
                return _ok(
                    await client.patch(f"{base}/{oid}/draft", json=b)
                )
            if action == "publish":
                return _ok(
                    await client.post(f"{base}/{oid}/draft/publish")
                )
            # unpublish
            return _ok(await client.post(f"{base}/{oid}/unpublish"))

        # -- Page-like draft / publish / schedule / clone --
        if resource in _PAGE_LIKE and action in (
            "get_draft", "update_draft", "push_live",
            "reset_draft", "schedule", "clone",
        ):
            return await _handle_page_extras(
                client, action, base, oid, b, publish_date,
            )

        # ---------------------------------------------------------------
        # Standard CRUD fallthrough
        # ---------------------------------------------------------------

        if action == "list":
            params: dict[str, Any] = {}
            if limit is not None:
                params["limit"] = limit
            if after is not None:
                params["after"] = after
            if archived is not None:
                params["archived"] = archived
            return _ok(await client.get(base, params=params or None))

        if action == "get":
            if not oid:
                return _err("object_id required")
            return _ok(await client.get(f"{base}/{oid}"))

        if action == "create":
            return _ok(await client.post(base, json=b))

        if action == "update":
            if not oid:
                return _err("object_id required")
            return _ok(await client.patch(f"{base}/{oid}", json=b))

        if action == "delete":
            if not oid:
                return _err("object_id required")
            result = await client.delete(f"{base}/{oid}")
            if result is not None:
                return result
            return {"deleted": True, "id": oid}

        return _err(f"Unhandled: resource={resource}, action={action}")

    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Handler helpers for special / complex resources
# ---------------------------------------------------------------------------


async def _handle_audit_logs(
    client: Any,
    action: str,
    b: dict[str, Any],
    limit: int | None,
    after: str | None,
) -> dict[str, Any]:
    if action == "list":
        params: dict[str, Any] = {}
        if limit is not None:
            params["limit"] = limit
        if after is not None:
            params["after"] = after
        for k in (
            "before", "eventType", "objectId",
            "objectType", "sort", "userId",
        ):
            if k in b:
                params[k] = b[k]
        return _ok(await client.get(_AUDIT, params=params or None))
    # export
    return _ok(await client.post(f"{_AUDIT}/export", json=b))


async def _handle_hubdb_rows(
    client: Any,
    action: str,
    table_id: str | None,
    b: dict[str, Any],
    limit: int | None,
    after: str | None,
) -> dict[str, Any]:
    if not table_id:
        return _err("object_id (table ID or name) required for hubdb_rows")
    tbl = f"{_HUBDB}/tables/{table_id}"

    if action == "list":
        params: dict[str, Any] = {}
        if limit is not None:
            params["limit"] = limit
        if after is not None:
            params["after"] = after
        return _ok(
            await client.get(f"{tbl}/rows", params=params or None)
        )
    if action == "get":
        row_id = b.get("rowId")
        if not row_id:
            return _err("body.rowId required for hubdb_rows get")
        return _ok(await client.get(f"{tbl}/rows/{row_id}"))
    if action == "create":
        return _ok(await client.post(f"{tbl}/rows", json=b))
    if action == "update":
        row_id = b.pop("rowId", None)
        if not row_id:
            return _err("body.rowId required for hubdb_rows update")
        return _ok(
            await client.patch(f"{tbl}/rows/{row_id}/draft", json=b)
        )
    # delete
    row_id = b.get("rowId")
    if not row_id:
        return _err("body.rowId required for hubdb_rows delete")
    result = await client.delete(f"{tbl}/rows/{row_id}/draft")
    if result is not None:
        return result
    return {"deleted": True, "rowId": row_id}


async def _handle_site_search(
    client: Any,
    action: str,
    oid: str | None,
    b: dict[str, Any],
    limit: int | None,
) -> dict[str, Any]:
    if action == "search":
        params: dict[str, Any] = {}
        if b.get("q"):
            params["q"] = b["q"]
        if limit is not None:
            params["limit"] = limit
        for k in ("offset", "type", "domain", "language"):
            if b.get(k):
                params[k] = b[k]
        return _ok(
            await client.get(
                f"{_SITE_SEARCH}/search", params=params or None,
            )
        )
    # indexed_data
    content_id = oid or b.get("contentId")
    if not content_id:
        return _err(
            "object_id or body.contentId required for indexed_data"
        )
    return _ok(
        await client.get(f"{_SITE_SEARCH}/indexed-data/{content_id}")
    )


async def _handle_source_code(
    client: Any,
    action: str,
    b: dict[str, Any],
) -> dict[str, Any]:
    env = b.get("environment")
    path = b.get("path")
    if not env or not path:
        return _err(
            "body.environment and body.path required for source_code"
        )

    if action == "get":
        return _ok(
            await client.get(f"{_SOURCE_CODE}/{env}/content/{path}")
        )
    if action == "upsert":
        content = b.get("content")
        if content is None:
            return _err("body.content required for source_code upsert")
        return _ok(
            await client.put(
                f"{_SOURCE_CODE}/{env}/content/{path}",
                json={"content": content},
            )
        )
    if action == "delete":
        result = await client.delete(
            f"{_SOURCE_CODE}/{env}/content/{path}"
        )
        if result is not None:
            return result
        return {"deleted": True, "path": path}
    # metadata
    return _ok(
        await client.get(f"{_SOURCE_CODE}/{env}/metadata/{path}")
    )


async def _handle_transactional(
    client: Any,
    action: str,
    oid: str | None,
    b: dict[str, Any],
) -> dict[str, Any]:
    if action == "send":
        return _ok(
            await client.post(
                f"{_TRANSACTIONAL}/single-email/send", json=b,
            )
        )
    if action == "smtp_tokens_list":
        return _ok(await client.get(f"{_TRANSACTIONAL}/smtp-tokens"))
    if action == "smtp_tokens_create":
        return _ok(
            await client.post(f"{_TRANSACTIONAL}/smtp-tokens", json=b)
        )
    # smtp_tokens_get / smtp_tokens_delete need a token ID
    token_id = oid or b.get("tokenId")
    if not token_id:
        return _err("object_id or body.tokenId required")
    if action == "smtp_tokens_get":
        return _ok(
            await client.get(f"{_TRANSACTIONAL}/smtp-tokens/{token_id}")
        )
    # smtp_tokens_delete
    await client.delete(f"{_TRANSACTIONAL}/smtp-tokens/{token_id}")
    return {"deleted": True, "tokenId": token_id}


async def _handle_subscriptions(
    client: Any,
    action: str,
    b: dict[str, Any],
) -> dict[str, Any]:
    if action == "list":
        return _ok(await client.get(f"{_SUBS}/definitions"))
    email = b.get("emailAddress")
    if not email:
        return _err("body.emailAddress required for subscriptions")
    if action == "get_status":
        channel = b.get("channel", "EMAIL")
        return _ok(
            await client.get(
                f"{_SUBS}/statuses/{email}",
                params={"channel": channel},
            )
        )
    # update_status
    sub_body = {k: v for k, v in b.items() if k != "emailAddress"}
    return _ok(
        await client.post(f"{_SUBS}/statuses/{email}", json=sub_body)
    )


async def _handle_campaign_extras(
    client: Any,
    action: str,
    base: str,
    oid: str | None,
    b: dict[str, Any],
) -> dict[str, Any]:
    if action == "batch_read":
        return _ok(await client.post(f"{base}/batch/read", json=b))
    if not oid:
        return _err("campaign_id or object_id required")
    asset_type = b.get("assetType")
    if not asset_type:
        return _err("body.assetType required")
    if action == "assets_list":
        return _ok(
            await client.get(f"{base}/{oid}/assets/{asset_type}")
        )
    asset_id = b.get("assetId")
    if not asset_id:
        return _err("body.assetId required")
    if action == "assets_add":
        return _ok(
            await client.put(
                f"{base}/{oid}/assets/{asset_type}/{asset_id}"
            )
        )
    # assets_remove
    await client.delete(
        f"{base}/{oid}/assets/{asset_type}/{asset_id}"
    )
    return {
        "removed": True,
        "campaignId": oid,
        "assetType": asset_type,
        "assetId": asset_id,
    }


async def _handle_mktg_event_extras(
    client: Any,
    action: str,
    base: str,
    b: dict[str, Any],
    external_event_id: str | None,
    external_account_id: str | None,
) -> dict[str, Any]:
    if action == "search":
        q = b.get("q", "")
        return _ok(
            await client.get(
                f"{base}/events/search", params={"q": q},
            )
        )
    if action == "upsert":
        ext_eid = external_event_id or b.pop("externalEventId", None)
        if not ext_eid:
            return _err(
                "external_event_id or body.externalEventId required"
            )
        if external_account_id:
            b.setdefault("externalAccountId", external_account_id)
        return _ok(
            await client.put(f"{base}/events/{ext_eid}", json=b)
        )
    # attendance
    ext_eid = external_event_id or b.get("externalEventId")
    ext_aid = external_account_id or b.get("externalAccountId")
    subscriber_state = b.get("subscriberState")
    inputs = b.get("inputs")
    if not ext_eid or not subscriber_state or not inputs:
        return _err(
            "external_event_id, body.subscriberState, "
            "and body.inputs required for attendance"
        )
    params: dict[str, Any] = {}
    if ext_aid:
        params["externalAccountId"] = ext_aid
    return _ok(
        await client.post(
            f"{base}/events/{ext_eid}/{subscriber_state}/email-upsert",
            json={"inputs": inputs},
            params=params or None,
        )
    )


async def _handle_email_extras(
    client: Any,
    action: str,
    base: str,
    oid: str | None,
    b: dict[str, Any],
    publish_date: str | None,
) -> dict[str, Any]:
    if action == "push_live":
        if not oid:
            return _err("object_id required")
        return _ok(
            await client.post(f"{base}/{oid}/draft/push-live")
        )
    if action == "schedule":
        if not oid:
            return _err("object_id required")
        date = publish_date or b.get("publishDate")
        if not date:
            return _err("publish_date or body.publishDate required")
        return _ok(
            await client.post(
                f"{base}/{oid}/schedule",
                json={"publishDate": date},
            )
        )
    # clone
    clone_id = oid or b.get("id")
    if not clone_id:
        return _err("object_id required for clone")
    payload: dict[str, Any] = {"id": clone_id}
    if b.get("cloneName"):
        payload["cloneName"] = b["cloneName"]
    return _ok(await client.post(f"{base}/clone", json=payload))


async def _handle_page_extras(
    client: Any,
    action: str,
    base: str,
    oid: str | None,
    b: dict[str, Any],
    publish_date: str | None,
) -> dict[str, Any]:
    if action == "get_draft":
        if not oid:
            return _err("object_id required")
        return _ok(await client.get(f"{base}/{oid}/draft"))
    if action == "update_draft":
        if not oid:
            return _err("object_id required")
        return _ok(
            await client.patch(f"{base}/{oid}/draft", json=b)
        )
    if action == "push_live":
        if not oid:
            return _err("object_id required")
        return _ok(
            await client.post(f"{base}/{oid}/draft/push-live")
        )
    if action == "reset_draft":
        if not oid:
            return _err("object_id required")
        return _ok(
            await client.post(f"{base}/{oid}/draft/reset")
        )
    if action == "schedule":
        schedule_id = oid or b.get("id")
        date = publish_date or b.get("publishDate")
        if not schedule_id or not date:
            return _err("object_id and publish_date required")
        return _ok(
            await client.post(
                f"{base}/schedule",
                json={"id": schedule_id, "publishDate": date},
            )
        )
    # clone
    clone_id = oid or b.get("id")
    if not clone_id:
        return _err("object_id required for clone")
    payload: dict[str, Any] = {"id": clone_id}
    if b.get("cloneName"):
        payload["cloneName"] = b["cloneName"]
    return _ok(await client.post(f"{base}/clone", json=payload))
