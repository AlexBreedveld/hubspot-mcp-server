"""Unified CRM proxy tool for the HubSpot MCP Server.

Consolidates all CRM object CRUD, batch, search, merge, and GDPR-delete
operations into a single ``hubspot_crm`` MCP tool that dispatches based on
``action`` and ``object_type`` parameters.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# CRM Object Registry
# ---------------------------------------------------------------------------
# Keyed by the canonical object_type name that callers pass in.
# Values: (path_segment, has_merge, has_gdpr_delete, is_read_only)

_CRM_OBJECTS: dict[str, tuple[str, bool, bool, bool]] = {
    "companies":              ("companies", True, False, False),
    "contacts":               ("contacts", True, True, False),
    "deals":                  ("0-3", True, False, False),
    "tickets":                ("tickets", True, False, False),
    "products":               ("products", False, False, False),
    "line_items":             ("line_items", False, False, False),
    "quotes":                 ("quotes", False, False, False),
    "orders":                 ("orders", False, False, False),
    "invoices":               ("invoices", False, False, False),
    "leads":                  ("leads", False, False, False),
    "projects":               ("projects", False, False, False),
    "contracts":              ("contracts", False, False, False),
    "commerce_subscriptions": ("commerce_subscriptions", False, False, False),
    "commerce_payments":      ("commerce_payments", False, False, False),
    "courses":                ("courses", False, False, False),
    "services":               ("services", False, False, False),
    "listings":               ("listings", False, False, False),
    "carts":                  ("carts", False, False, False),
    "appointments":           ("appointments", False, False, False),
    "taxes":                  ("taxes", False, False, False),
    "discounts":              ("discounts", False, False, False),
    "fees":                   ("fees", False, False, False),
    "feedback_submissions":   ("feedback_submissions", False, False, True),
    "deal_splits":            ("deal_splits", False, False, False),
}

_BASE = "/crm/objects/2026-03"

_VALID_ACTIONS = {
    "list", "get", "create", "update", "delete", "search",
    "batch_create", "batch_read", "batch_update", "batch_archive",
    "batch_upsert", "merge", "gdpr_delete",
}

_WRITE_ACTIONS = {
    "create", "update", "delete",
    "batch_create", "batch_update", "batch_archive", "batch_upsert",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _err(msg: str) -> dict:
    return {"error": msg}


def _base_path(seg: str) -> str:
    return f"{_BASE}/{seg}"


# ---------------------------------------------------------------------------
# Action handlers
# ---------------------------------------------------------------------------

async def _do_list(bp: str, *, properties_list, limit, after, archived, **_) -> dict:
    client = get_client()
    params: dict = {"limit": limit, "archived": archived}
    if after:
        params["after"] = after
    if properties_list:
        params["properties"] = ",".join(properties_list)
    return await client.get(bp, params=params)


async def _do_get(bp: str, *, object_id, properties_list, associations, **_) -> dict:
    client = get_client()
    params: dict = {}
    if properties_list:
        params["properties"] = ",".join(properties_list)
    if associations:
        params["associations"] = ",".join(a if isinstance(a, str) else str(a) for a in associations)
    return await client.get(f"{bp}/{object_id}", params=params or None)


async def _do_create(bp: str, *, properties, associations, **_) -> dict:
    client = get_client()
    body: dict = {"properties": properties}
    if associations:
        body["associations"] = associations
    return await client.post(bp, json=body)


async def _do_update(bp: str, *, object_id, properties, **_) -> dict:
    client = get_client()
    return await client.patch(f"{bp}/{object_id}", json={"properties": properties})


async def _do_delete(bp: str, *, object_id, prefix, **_) -> dict:
    client = get_client()
    await client.delete(f"{bp}/{object_id}")
    return {"success": True, "message": f"{prefix} {object_id} archived successfully"}


async def _do_search(bp: str, *, query, filter_groups, sorts, properties_list, limit, after, **_) -> dict:
    client = get_client()
    body: dict = {"limit": limit}
    if query:
        body["query"] = query
    if filter_groups:
        body["filterGroups"] = filter_groups
    if properties_list:
        body["properties"] = properties_list
    if after is not None:
        body["after"] = after
    if sorts:
        body["sorts"] = sorts
    return await client.post(f"{bp}/search", json=body)


async def _do_batch_create(bp: str, *, inputs, **_) -> dict:
    client = get_client()
    return await client.post(f"{bp}/batch/create", json={"inputs": inputs})


async def _do_batch_read(bp: str, *, inputs, properties_list, id_property, **_) -> dict:
    client = get_client()
    body: dict = {"inputs": inputs}
    if properties_list:
        body["properties"] = properties_list
    if id_property:
        body["idProperty"] = id_property
    return await client.post(f"{bp}/batch/read", json=body)


async def _do_batch_update(bp: str, *, inputs, **_) -> dict:
    client = get_client()
    return await client.post(f"{bp}/batch/update", json={"inputs": inputs})


async def _do_batch_archive(bp: str, *, inputs, prefix, **_) -> dict:
    client = get_client()
    await client.post(f"{bp}/batch/archive", json={"inputs": inputs})
    return {"success": True, "message": f"Batch of {prefix} archived successfully"}


async def _do_batch_upsert(bp: str, *, inputs, **_) -> dict:
    client = get_client()
    return await client.post(f"{bp}/batch/upsert", json={"inputs": inputs})


async def _do_merge(bp: str, *, primary_object_id, object_id_to_merge, **_) -> dict:
    client = get_client()
    return await client.post(
        f"{bp}/merge",
        json={
            "primaryObjectId": primary_object_id,
            "objectIdToMerge": object_id_to_merge,
        },
    )


async def _do_gdpr_delete(bp: str, *, object_id, id_property, **_) -> dict:
    client = get_client()
    await client.post(
        f"{bp}/gdpr-delete",
        json={"objectId": object_id, "idProperty": id_property or "id"},
    )
    return {"success": True, "message": f"{object_id} GDPR-deleted successfully"}


_DISPATCH = {
    "list":          _do_list,
    "get":           _do_get,
    "create":        _do_create,
    "update":        _do_update,
    "delete":        _do_delete,
    "search":        _do_search,
    "batch_create":  _do_batch_create,
    "batch_read":    _do_batch_read,
    "batch_update":  _do_batch_update,
    "batch_archive": _do_batch_archive,
    "batch_upsert":  _do_batch_upsert,
    "merge":         _do_merge,
    "gdpr_delete":   _do_gdpr_delete,
}


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def _validate(
    action: str,
    object_type: str,
    *,
    object_id: str | None,
    properties: dict | None,
    inputs: list | None,
    primary_object_id: str | None,
    object_id_to_merge: str | None,
) -> str | None:
    """Return an error message string, or None if valid."""
    if object_type not in _CRM_OBJECTS:
        return (
            f"Unknown object_type '{object_type}'. "
            f"Valid types: {', '.join(sorted(_CRM_OBJECTS))}"
        )

    if action not in _VALID_ACTIONS:
        return (
            f"Unknown action '{action}'. "
            f"Valid actions: {', '.join(sorted(_VALID_ACTIONS))}"
        )

    _seg, has_merge, has_gdpr_delete, is_read_only = _CRM_OBJECTS[object_type]

    if is_read_only and action in _WRITE_ACTIONS:
        return f"'{object_type}' is read-only; '{action}' is not supported."

    if action == "merge" and not has_merge:
        return f"'{object_type}' does not support merge."

    if action == "gdpr_delete" and not has_gdpr_delete:
        return f"'{object_type}' does not support gdpr_delete."

    if action in ("get", "update", "delete") and not object_id:
        return f"'object_id' is required for action '{action}'."

    if action == "gdpr_delete" and not object_id:
        return "'object_id' is required for action 'gdpr_delete'."

    if action in ("create", "update") and not properties:
        return f"'properties' dict is required for action '{action}'."

    if action in ("batch_create", "batch_read", "batch_update", "batch_archive", "batch_upsert") and not inputs:
        return f"'inputs' list is required for action '{action}'."

    if action == "merge":
        if not primary_object_id or not object_id_to_merge:
            return "'primary_object_id' and 'object_id_to_merge' are required for merge."

    return None


# ---------------------------------------------------------------------------
# MCP tool
# ---------------------------------------------------------------------------

@mcp.tool()
async def hubspot_crm(
    action: str,
    object_type: str,
    object_id: str | None = None,
    properties: dict | None = None,
    associations: list[dict] | None = None,
    query: str | None = None,
    filter_groups: list[dict] | None = None,
    sorts: list[dict] | None = None,
    properties_list: list[str] | None = None,
    limit: int = 10,
    after: str | None = None,
    archived: bool = False,
    inputs: list[dict] | None = None,
    id_property: str | None = None,
    primary_object_id: str | None = None,
    object_id_to_merge: str | None = None,
) -> dict:
    """Unified CRM tool — perform any action on any HubSpot CRM object type.

    Actions (required params):
      list        — properties_list, limit, after, archived
      get         — object_id, properties_list, associations
      create      — properties, associations
      update      — object_id, properties
      delete      — object_id
      search      — query, filter_groups, sorts, properties_list, limit, after
      batch_create — inputs (list of {properties: {...}})
      batch_read  — inputs (list of {id: "..."}), properties_list, id_property
      batch_update — inputs (list of {id, properties})
      batch_archive — inputs (list of {id: "..."})
      batch_upsert — inputs (list of {id, idProperty, properties})
      merge       — primary_object_id, object_id_to_merge
      gdpr_delete — object_id, id_property

    Object types: appointments, carts, commerce_payments, commerce_subscriptions,
      companies, contacts, contracts, courses, deal_splits, deals, discounts,
      feedback_submissions (read-only), fees, invoices, leads, line_items,
      listings, orders, products, projects, quotes, services, taxes, tickets

    Merge: companies, contacts, deals, tickets only.
    GDPR delete: contacts only.
    Read-only (no create/update/delete): feedback_submissions.

    Note: use properties_list (list[str]) for property names to retrieve;
    use properties (dict) for create/update payloads.

    Examples:
      {"action":"list","object_type":"contacts","limit":5}
      {"action":"create","object_type":"deals","properties":{"dealname":"New","amount":"1000"}}
      {"action":"search","object_type":"companies","query":"Acme","properties_list":["name"]}
    """
    # Validate
    err = _validate(
        action, object_type,
        object_id=object_id,
        properties=properties,
        inputs=inputs,
        primary_object_id=primary_object_id,
        object_id_to_merge=object_id_to_merge,
    )
    if err:
        return _err(err)

    seg = _CRM_OBJECTS[object_type][0]
    bp = _base_path(seg)

    try:
        result = await _DISPATCH[action](
            bp,
            object_id=object_id,
            properties=properties,
            associations=associations,
            query=query,
            filter_groups=filter_groups,
            sorts=sorts,
            properties_list=properties_list,
            limit=limit,
            after=after,
            archived=archived,
            inputs=inputs,
            id_property=id_property,
            primary_object_id=primary_object_id,
            object_id_to_merge=object_id_to_merge,
            prefix=object_type,
        )
        return result if result is not None else {"success": True}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
