"""Consolidated settings proxy tool for the HubSpot MCP Server.

Replaces individual tools from settings.py, webhooks.py, and files.py with a
single parameterised ``hubspot_settings`` tool to reduce context-window usage.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_ACCOUNT_BASE = "/account-info/2026-03"
_CURRENCY_BASE = "/settings/currencies/2026-03"
_USERS_BASE = "/settings/users/2026-03"
_TAX_BASE = "/tax-rates/2026-03/tax-rates"
_WH_BASE = "/webhooks/2026-03"
_OAUTH_BASE = "/oauth/2026-03"
_FILES = "/files/2026-03/files"
_MEETING_LINKS = "/scheduler/2026-03/meetings/meeting-links"


def _params(**kw: object) -> dict | None:
    d = {k: v for k, v in kw.items() if v is not None}
    return d or None


def _err(e: HubSpotError) -> dict:
    return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_settings(
    resource: str,
    action: str,
    object_id: str | None = None,
    body: dict | None = None,
    limit: int | None = None,
    after: str | None = None,
    folder_path: str | None = None,
    file_name: str | None = None,
    app_id: int | None = None,
    business_unit_id: str | None = None,
) -> dict:
    """Manage HubSpot settings: account info, users, currencies, webhooks, files, and more.

    Resources & actions
    -------------------
    account_info: get, api_usage
      get: portal details. api_usage: daily private-app API usage.
    audit_logs: list, login, security
      list: general audit logs. login/security: specialised logs.
      Params: limit, after. body: actingUserId, category, objectType (for list).
    business_units: list
      body.userId required. body.name, body.properties optional filters.
    currencies: list, create, update, delete, get_company, update_company
      object_id = exchangeRateId (update/delete). body for create/update.
      update_company: body.currencyCode.
    users: list, get, create, update, delete, list_roles, list_teams
      object_id = userId. body for create (email required) / update.
    tax_rates: list, get
      object_id = taxRateId. body.active filter for list.
    webhooks: get_settings, update_settings, delete_settings,
              list_subscriptions, get_subscription, create_subscription,
              update_subscription, delete_subscription, batch_update_subscriptions
      app_id required. object_id = subscriptionId where needed. body for create/update.
    oauth: introspect, revoke
      body.token required.
    files: list, get, get_signed_url, delete, import_from_url
      object_id = fileId. list: limit, after, body.sort/name/type/folderId.
      import_from_url: body with url, access, optional folderPath, name, overwrite.
    meeting_links: list, get
      object_id = slug for get. body.timezone optional.

    Examples:
      hubspot_settings(resource="account_info", action="get")
      hubspot_settings(resource="webhooks", action="list_subscriptions", app_id=12345)
      hubspot_settings(resource="files", action="list", limit=5)
    """
    client = get_client()
    resource = resource.lower().strip()
    action = action.lower().strip()

    try:
        # ---- Account Info ----
        if resource == "account_info":
            if action == "get":
                return await client.get(f"{_ACCOUNT_BASE}/details")
            if action == "api_usage":
                return await client.get(f"{_ACCOUNT_BASE}/api-usage/daily/private-apps")

        # ---- Audit Logs ----
        elif resource == "audit_logs":
            if action == "list":
                p: dict = {}
                if limit is not None:
                    p["limit"] = limit
                if after is not None:
                    p["after"] = after
                if body:
                    for k in ("actingUserId", "category", "objectType"):
                        if k in body:
                            p[k] = body[k]
                return await client.get(
                    f"{_ACCOUNT_BASE}/activity/audit-logs", params=p or None,
                )
            if action == "login":
                return await client.get(
                    f"{_ACCOUNT_BASE}/activity/login",
                    params=_params(limit=limit, after=after),
                )
            if action == "security":
                return await client.get(
                    f"{_ACCOUNT_BASE}/activity/security",
                    params=_params(limit=limit, after=after),
                )

        # ---- Business Units ----
        elif resource == "business_units":
            if action == "list":
                uid = business_unit_id or (body or {}).get("userId")
                if not uid:
                    return {"error": "business_unit_id or body.userId required for business_units/list"}
                p2: dict = {}
                if body:
                    if "name" in body:
                        p2["name"] = body["name"]
                    if "properties" in body:
                        p2["properties"] = body["properties"]
                return await client.get(
                    f"/business-units/public/2026-03/business-units/user/{uid}",
                    params=p2 or None,
                )

        # ---- Currencies ----
        elif resource == "currencies":
            if action == "list":
                return await client.get(
                    f"{_CURRENCY_BASE}/exchange-rates",
                    params=_params(limit=limit, after=after),
                )
            if action == "create":
                return await client.post(f"{_CURRENCY_BASE}/exchange-rates", json=body or {})
            if action == "update":
                if not object_id:
                    return {"error": "object_id (exchangeRateId) required for currencies/update"}
                return await client.patch(
                    f"{_CURRENCY_BASE}/exchange-rates/{object_id}", json=body or {},
                )
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (exchangeRateId) required for currencies/delete"}
                await client.delete(f"{_CURRENCY_BASE}/exchange-rates/{object_id}")
                return {"success": True, "message": f"Exchange rate {object_id} deleted"}
            if action == "get_company":
                return await client.get(f"{_CURRENCY_BASE}/company-currency")
            if action == "update_company":
                if not body or "currencyCode" not in body:
                    return {"error": "body.currencyCode required for currencies/update_company"}
                return await client.put(f"{_CURRENCY_BASE}/company-currency", json=body)

        # ---- Users (Provisioning) ----
        elif resource == "users":
            if action == "list":
                return await client.get(_USERS_BASE, params=_params(limit=limit, after=after))
            if action == "get":
                if not object_id:
                    return {"error": "object_id (userId) required for users/get"}
                id_prop = (body or {}).get("idProperty")
                return await client.get(
                    f"{_USERS_BASE}/{object_id}",
                    params=_params(idProperty=id_prop),
                )
            if action == "create":
                return await client.post(_USERS_BASE, json=body or {})
            if action == "update":
                if not object_id:
                    return {"error": "object_id (userId) required for users/update"}
                return await client.put(f"{_USERS_BASE}/{object_id}", json=body or {})
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (userId) required for users/delete"}
                await client.delete(f"{_USERS_BASE}/{object_id}")
                return {"success": True, "message": f"User {object_id} deleted"}
            if action == "list_roles":
                return await client.get(f"{_USERS_BASE}/roles")
            if action == "list_teams":
                return await client.get(f"{_USERS_BASE}/teams")

        # ---- Tax Rates ----
        elif resource == "tax_rates":
            if action == "list":
                active = (body or {}).get("active")
                return await client.get(
                    _TAX_BASE, params=_params(active=active, after=after, limit=limit),
                )
            if action == "get":
                if not object_id:
                    return {"error": "object_id (taxRateId) required for tax_rates/get"}
                return await client.get(f"{_TAX_BASE}/{object_id}")

        # ---- Webhooks ----
        elif resource == "webhooks":
            aid = str(app_id) if app_id is not None else (body or {}).get("appId")
            if not aid:
                return {"error": "app_id is required for all webhook operations"}

            if action == "get_settings":
                return await client.get(f"{_WH_BASE}/{aid}/settings")
            if action == "update_settings":
                return await client.put(f"{_WH_BASE}/{aid}/settings", json=body or {})
            if action == "delete_settings":
                await client.delete(f"{_WH_BASE}/{aid}/settings")
                return {"success": True, "message": f"Webhook settings for app {aid} deleted"}
            if action == "list_subscriptions":
                return await client.get(f"{_WH_BASE}/{aid}/subscriptions")
            if action == "get_subscription":
                if not object_id:
                    return {"error": "object_id (subscriptionId) required"}
                return await client.get(f"{_WH_BASE}/{aid}/subscriptions/{object_id}")
            if action == "create_subscription":
                return await client.post(f"{_WH_BASE}/{aid}/subscriptions", json=body or {})
            if action == "update_subscription":
                if not object_id:
                    return {"error": "object_id (subscriptionId) required"}
                return await client.patch(
                    f"{_WH_BASE}/{aid}/subscriptions/{object_id}", json=body or {},
                )
            if action == "delete_subscription":
                if not object_id:
                    return {"error": "object_id (subscriptionId) required"}
                await client.delete(f"{_WH_BASE}/{aid}/subscriptions/{object_id}")
                return {"success": True, "message": f"Subscription {object_id} deleted"}
            if action == "batch_update_subscriptions":
                return await client.post(
                    f"{_WH_BASE}/{aid}/subscriptions/batch/update", json=body or {},
                )

        # ---- OAuth ----
        elif resource == "oauth":
            if not body or "token" not in body:
                return {"error": "body.token required for oauth operations"}
            if action == "introspect":
                return await client.post(f"{_OAUTH_BASE}/token/introspect", json=body)
            if action == "revoke":
                return await client.post(f"{_OAUTH_BASE}/token/revoke", json=body)

        # ---- Files ----
        elif resource == "files":
            if action == "list":
                fp: dict = {"limit": limit or 10}
                if after:
                    fp["after"] = after
                if body:
                    for k in ("sort", "name", "type", "folderId"):
                        if k in body:
                            fp[k] = body[k]
                return await client.get(f"{_FILES}/search", params=fp)
            if action == "get":
                if not object_id:
                    return {"error": "object_id (fileId) required for files/get"}
                return await client.get(f"{_FILES}/{object_id}")
            if action == "get_signed_url":
                if not object_id:
                    return {"error": "object_id (fileId) required for files/get_signed_url"}
                return await client.get(f"{_FILES}/{object_id}/signed-url")
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (fileId) required for files/delete"}
                await client.delete(f"{_FILES}/{object_id}")
                return {"deleted": True, "fileId": object_id}
            if action == "import_from_url":
                if not body or "url" not in body or "access" not in body:
                    return {"error": "body must contain 'url' and 'access' for files/import_from_url"}
                return await client.post(f"{_FILES}/import-from-url/async", json=body)

        # ---- Meeting Links ----
        elif resource == "meeting_links":
            if action == "list":
                return await client.get(_MEETING_LINKS)
            if action == "get":
                if not object_id:
                    return {"error": "object_id (slug) required for meeting_links/get"}
                tz = (body or {}).get("timezone")
                return await client.get(
                    f"{_MEETING_LINKS}/book/{object_id}", params=_params(timezone=tz),
                )

        else:
            return {
                "error": f"Unknown resource '{resource}'. "
                "Valid: account_info, audit_logs, business_units, currencies, "
                "users, tax_rates, webhooks, oauth, files, meeting_links"
            }

        return {
            "error": f"Unknown action '{action}' for resource '{resource}'. "
            "Check the docstring for valid actions."
        }

    except HubSpotError as e:
        return _err(e)
