"""Settings tool module for the HubSpot MCP Server.

Registers tools for Business Units, Account Info, Audit Logs, Multicurrency,
User Provisioning, and Tax Rates.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_ACCOUNT_BASE = "/account-info/2026-03"
_CURRENCY_BASE = "/settings/currencies/2026-03"
_USERS_BASE = "/settings/users/2026-03"
_TAX_BASE = "/tax-rates/2026-03/tax-rates"


# ---------------------------------------------------------------------------
# Business Units (read-only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_business_units_list(
    userId: str,
    name: list[str] | None = None,
    properties: list[str] | None = None,
) -> dict:
    """Returns business units (brands) for a HubSpot user. Requires Enterprise.

    Note: UI calls them "brands" now.

    Args:
        userId: HubSpot user ID to retrieve business units for
        name: Optional filter by business unit name(s)
        properties: Optional list of properties to include in the response
    """
    client = get_client()
    params: dict = {}
    if name is not None:
        params["name"] = name
    if properties is not None:
        params["properties"] = properties
    try:
        return await client.get(
            f"/business-units/public/2026-03/business-units/user/{userId}",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Account Info
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_account_info_get() -> dict:
    """Returns portal details including portalId, timeZone, companyCurrency,
    accountType (STANDARD/DEVELOPER_TEST/SANDBOX/APP_DEVELOPER),
    dataHostingLocation.
    """
    client = get_client()
    try:
        return await client.get(f"{_ACCOUNT_BASE}/details")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_account_api_usage() -> dict:
    """Returns daily API usage for private apps."""
    client = get_client()
    try:
        return await client.get(
            f"{_ACCOUNT_BASE}/api-usage/daily/private-apps"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Audit Logs
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_audit_logs_list(
    limit: int | None = None,
    after: str | None = None,
    actingUserId: str | None = None,
    category: str | None = None,
    objectType: str | None = None,
) -> dict:
    """Retrieve audit logs. Scope: user-action-audits-read.

    Args:
        limit: Maximum number of entries to return
        after: Pagination cursor from previous response
        actingUserId: Filter by the user who performed the action
        category: Filter by audit log category
        objectType: Filter by object type
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if actingUserId is not None:
        params["actingUserId"] = actingUserId
    if category is not None:
        params["category"] = category
    if objectType is not None:
        params["objectType"] = objectType
    try:
        return await client.get(
            f"{_ACCOUNT_BASE}/activity/audit-logs", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_login_audit_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """Retrieve login activity audit logs. Scope: login-audit-access.

    Args:
        limit: Maximum number of entries to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(
            f"{_ACCOUNT_BASE}/activity/login", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_security_audit_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """Retrieve security history audit logs. Scope: critical-actions-access.

    Args:
        limit: Maximum number of entries to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(
            f"{_ACCOUNT_BASE}/activity/security", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Multicurrency
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_currencies_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """List currencies and exchange rates.

    Args:
        limit: Maximum number of entries to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(
            f"{_CURRENCY_BASE}/exchange-rates", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_currencies_create(
    conversionRate: float,
    effectiveAt: str,
    fromCurrencyCode: str,
) -> dict:
    """Create a new exchange rate for a currency.

    Args:
        conversionRate: The conversion rate from the currency to the company
            currency
        effectiveAt: ISO 8601 timestamp when the rate becomes effective
        fromCurrencyCode: The source currency code (e.g. "EUR", "GBP")
    """
    client = get_client()
    body: dict = {
        "conversionRate": conversionRate,
        "effectiveAt": effectiveAt,
        "fromCurrencyCode": fromCurrencyCode,
    }
    try:
        return await client.post(
            f"{_CURRENCY_BASE}/exchange-rates", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_currencies_update(
    exchangeRateId: str,
    conversionRate: float | None = None,
    effectiveAt: str | None = None,
) -> dict:
    """Update an existing exchange rate.

    Args:
        exchangeRateId: The exchange rate ID to update
        conversionRate: New conversion rate
        effectiveAt: New effective-at timestamp (ISO 8601)
    """
    client = get_client()
    body: dict = {}
    if conversionRate is not None:
        body["conversionRate"] = conversionRate
    if effectiveAt is not None:
        body["effectiveAt"] = effectiveAt
    try:
        return await client.patch(
            f"{_CURRENCY_BASE}/exchange-rates/{exchangeRateId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_currencies_delete(exchangeRateId: str) -> dict:
    """Delete an exchange rate for a currency.

    Args:
        exchangeRateId: The exchange rate ID to delete
    """
    client = get_client()
    try:
        await client.delete(
            f"{_CURRENCY_BASE}/exchange-rates/{exchangeRateId}"
        )
        return {
            "success": True,
            "message": f"Exchange rate {exchangeRateId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_company_currency_get() -> dict:
    """Get the company's base currency."""
    client = get_client()
    try:
        return await client.get(f"{_CURRENCY_BASE}/company-currency")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_company_currency_update(currencyCode: str) -> dict:
    """Update the company's base currency.

    Args:
        currencyCode: The new company currency code (e.g. "USD", "EUR")
    """
    client = get_client()
    body: dict = {"currencyCode": currencyCode}
    try:
        return await client.put(
            f"{_CURRENCY_BASE}/company-currency", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# User Provisioning
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_provisioning_users_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """List provisioned users.

    Args:
        limit: Maximum number of users to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(_USERS_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_users_get(
    userId: str,
    idProperty: str | None = None,
) -> dict:
    """Get a single provisioned user by ID or email.

    Args:
        userId: The user ID or email address to look up
        idProperty: Set to "EMAIL" to look up by email instead of user ID
    """
    client = get_client()
    params: dict = {}
    if idProperty is not None:
        params["idProperty"] = idProperty
    try:
        return await client.get(
            f"{_USERS_BASE}/{userId}", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_users_create(
    email: str,
    firstName: str | None = None,
    lastName: str | None = None,
    roleId: str | None = None,
    primaryTeamId: str | None = None,
) -> dict:
    """Create (provision) a new user.

    Args:
        email: Email address of the user to create
        firstName: First name of the user
        lastName: Last name of the user
        roleId: Role ID to assign to the user
        primaryTeamId: Primary team ID to assign the user to
    """
    client = get_client()
    body: dict = {"email": email}
    if firstName is not None:
        body["firstName"] = firstName
    if lastName is not None:
        body["lastName"] = lastName
    if roleId is not None:
        body["roleId"] = roleId
    if primaryTeamId is not None:
        body["primaryTeamId"] = primaryTeamId
    try:
        return await client.post(_USERS_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_users_update(
    userId: str,
    firstName: str | None = None,
    lastName: str | None = None,
    roleId: str | None = None,
    primaryTeamId: str | None = None,
) -> dict:
    """Update a provisioned user.

    Args:
        userId: The user ID to update
        firstName: New first name
        lastName: New last name
        roleId: New role ID
        primaryTeamId: New primary team ID
    """
    client = get_client()
    body: dict = {}
    if firstName is not None:
        body["firstName"] = firstName
    if lastName is not None:
        body["lastName"] = lastName
    if roleId is not None:
        body["roleId"] = roleId
    if primaryTeamId is not None:
        body["primaryTeamId"] = primaryTeamId
    try:
        return await client.put(f"{_USERS_BASE}/{userId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_users_delete(userId: str) -> dict:
    """Remove a provisioned user.

    Args:
        userId: The user ID to delete
    """
    client = get_client()
    try:
        await client.delete(f"{_USERS_BASE}/{userId}")
        return {
            "success": True,
            "message": f"User {userId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_roles_list() -> dict:
    """List all roles on the account (read-only)."""
    client = get_client()
    try:
        return await client.get(f"{_USERS_BASE}/roles")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_provisioning_teams_list() -> dict:
    """List all teams on the account (read-only)."""
    client = get_client()
    try:
        return await client.get(f"{_USERS_BASE}/teams")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Tax Rates (read-only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_tax_rates_list(
    active: bool | None = None,
    after: str | None = None,
    limit: int | None = None,
) -> dict:
    """List tax rates. Scope: tax-rate-group-read.

    Args:
        active: Filter by active status
        after: Pagination cursor from previous response
        limit: Maximum number of tax rates to return
    """
    client = get_client()
    params: dict = {}
    if active is not None:
        params["active"] = active
    if after is not None:
        params["after"] = after
    if limit is not None:
        params["limit"] = limit
    try:
        return await client.get(_TAX_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_tax_rates_get(taxRateId: str) -> dict:
    """Get a specific tax rate by ID.

    Args:
        taxRateId: The tax rate group ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_TAX_BASE}/{taxRateId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
