"""Marketing tools — Campaigns, Emails, Forms, Events, Transactional, Subscriptions.

Registers MCP tools for:
- Marketing Campaigns CRUD + assets + batch read
- Marketing Emails CRUD + publish/schedule/clone
- Single-send and Transactional email sending + SMTP tokens
- Marketing Events CRUD + search/upsert/attendance
- Forms (Beta) CRUD
- Communication Preferences (subscription management)
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# Campaigns — /marketing/campaigns/2026-03
# ---------------------------------------------------------------------------
_CAMPAIGNS = "/marketing/campaigns/2026-03"


@mcp.tool()
async def hubspot_campaigns_list(
    limit: int = 10,
    after: str | None = None,
) -> dict:
    """List marketing campaigns with optional pagination.

    Args:
        limit: Max campaigns to return (default 10)
        after: Pagination cursor from previous response

    Returns:
        dict with 'results' list and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    try:
        return await client.get(_CAMPAIGNS, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_get(
    campaignId: str,
) -> dict:
    """Get a single marketing campaign by ID.

    Args:
        campaignId: The campaign GUID

    Returns:
        dict with campaign id, properties, assets, createdAt, updatedAt
    """
    client = get_client()
    try:
        return await client.get(f"{_CAMPAIGNS}/{campaignId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_create(
    name: str,
    startDate: str | None = None,
    endDate: str | None = None,
    budgetItems: list[dict] | None = None,
    notes: str | None = None,
    goal: str | None = None,
) -> dict:
    """Create a marketing campaign.

    Args:
        name: Campaign name (hs_name)
        startDate: Start date ISO string (hs_start_date), optional
        endDate: End date ISO string (hs_end_date), optional
        budgetItems: List of budget item dicts, optional
        notes: Campaign notes (hs_notes), optional
        goal: DEPRECATED — hs_goal was sunsetted July 2025; value may be silently ignored

    Returns:
        dict with the created campaign
    """
    client = get_client()
    properties: dict = {"hs_name": name}
    if startDate:
        properties["hs_start_date"] = startDate
    if endDate:
        properties["hs_end_date"] = endDate
    if notes:
        properties["hs_notes"] = notes
    if goal:
        properties["hs_goal"] = goal
    body: dict = {"properties": properties}
    if budgetItems:
        body["budgetItems"] = budgetItems
    try:
        return await client.post(_CAMPAIGNS, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_update(
    campaignId: str,
    properties: dict,
) -> dict:
    """Update a marketing campaign.

    Args:
        campaignId: The campaign GUID
        properties: Dict of campaign property name → value pairs to update
            (e.g. hs_name, hs_start_date, hs_end_date, hs_notes, hs_campaign_status)

    Returns:
        dict with the updated campaign
    """
    client = get_client()
    try:
        return await client.patch(
            f"{_CAMPAIGNS}/{campaignId}", json={"properties": properties}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_delete(
    campaignId: str,
) -> dict:
    """Delete a marketing campaign. Always returns 204 regardless of existence.

    Args:
        campaignId: The campaign GUID
    """
    client = get_client()
    try:
        await client.delete(f"{_CAMPAIGNS}/{campaignId}")
        return {"deleted": True, "campaignId": campaignId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_assets_list(
    campaignId: str,
    assetType: str,
) -> dict:
    """List assets associated with a campaign, filtered by asset type.

    Args:
        campaignId: The campaign GUID
        assetType: Asset type to list (e.g. MARKETING_EMAIL, BLOG_POST, LANDING_PAGE,
            AD_CAMPAIGN, CTA, FORM, SOCIAL_BROADCAST, AUTOMATION_PLATFORM_FLOW, etc.)

    Returns:
        dict with list of asset associations
    """
    client = get_client()
    try:
        return await client.get(f"{_CAMPAIGNS}/{campaignId}/assets/{assetType}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_assets_add(
    campaignId: str,
    assetType: str,
    assetId: str,
) -> dict:
    """Add an asset association to a campaign.

    Args:
        campaignId: The campaign GUID
        assetType: Asset type (e.g. MARKETING_EMAIL, BLOG_POST, LANDING_PAGE, etc.)
        assetId: The asset's ID

    Returns:
        dict confirming the association
    """
    client = get_client()
    try:
        return await client.put(
            f"{_CAMPAIGNS}/{campaignId}/assets/{assetType}/{assetId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_assets_remove(
    campaignId: str,
    assetType: str,
    assetId: str,
) -> dict:
    """Remove an asset association from a campaign.

    Args:
        campaignId: The campaign GUID
        assetType: Asset type (e.g. MARKETING_EMAIL, BLOG_POST, etc.)
        assetId: The asset's ID
    """
    client = get_client()
    try:
        await client.delete(
            f"{_CAMPAIGNS}/{campaignId}/assets/{assetType}/{assetId}"
        )
        return {"removed": True, "campaignId": campaignId, "assetType": assetType, "assetId": assetId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_campaigns_batch_read(
    inputs: list[dict],
) -> dict:
    """Read a batch of campaigns by ID.

    Args:
        inputs: List of dicts, each with an 'id' key for the campaign GUID

    Returns:
        dict with 'results' list of campaign objects
    """
    client = get_client()
    try:
        return await client.post(f"{_CAMPAIGNS}/batch/read", json={"inputs": inputs})
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Marketing Emails — /marketing/emails/2026-03
# ---------------------------------------------------------------------------
_EMAILS = "/marketing/emails/2026-03"


@mcp.tool()
async def hubspot_marketing_emails_list(
    limit: int = 10,
    after: str | None = None,
) -> dict:
    """List marketing emails with optional pagination.

    Args:
        limit: Max emails to return (default 10)
        after: Pagination cursor from previous response

    Returns:
        dict with 'results' list and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    try:
        return await client.get(_EMAILS, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_get(
    emailId: str,
) -> dict:
    """Get a single marketing email by ID.

    Args:
        emailId: The marketing email ID

    Returns:
        dict with email details including subject, from, content, etc.
    """
    client = get_client()
    try:
        return await client.get(f"{_EMAILS}/{emailId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_create(
    name: str,
    subject: str | None = None,
    fromEmail: str | None = None,
    fromName: str | None = None,
    type: str | None = None,
    folderIdV2: str | None = None,
) -> dict:
    """Create a marketing email.

    Note: folderId is DEPRECATED — use folderIdV2 instead.
    This API cannot be used for sales emails (use Engagements API).

    Args:
        name: Email name (internal label)
        subject: Email subject line, optional
        fromEmail: Sender email address, optional
        fromName: Sender display name, optional
        type: Email type, optional
        folderIdV2: Folder ID (v2) to organize the email, optional

    Returns:
        dict with the created marketing email
    """
    client = get_client()
    body: dict = {"name": name}
    if subject:
        body["subject"] = subject
    if fromEmail:
        body["from"] = body.get("from", {})
        body["from"]["email"] = fromEmail
    if fromName:
        body["from"] = body.get("from", {})
        body["from"]["name"] = fromName
    if type:
        body["type"] = type
    if folderIdV2:
        body["folderIdV2"] = folderIdV2
    try:
        return await client.post(_EMAILS, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_update(
    emailId: str,
    properties: dict,
) -> dict:
    """Update a marketing email.

    Args:
        emailId: The marketing email ID
        properties: Dict of email fields to update (e.g. name, subject, content, etc.)

    Returns:
        dict with the updated marketing email
    """
    client = get_client()
    try:
        return await client.patch(f"{_EMAILS}/{emailId}", json=properties)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_delete(
    emailId: str,
) -> dict:
    """Delete a marketing email.

    Args:
        emailId: The marketing email ID
    """
    client = get_client()
    try:
        await client.delete(f"{_EMAILS}/{emailId}")
        return {"deleted": True, "emailId": emailId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_draft_push_live(
    emailId: str,
) -> dict:
    """Push the draft version of a marketing email live (publish).

    Requires Marketing Hub Enterprise or transactional email add-on.

    Args:
        emailId: The marketing email ID
    """
    client = get_client()
    try:
        return await client.post(f"{_EMAILS}/{emailId}/draft/push-live")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_schedule(
    emailId: str,
    publishDate: str,
) -> dict:
    """Schedule a marketing email for future sending.

    Args:
        emailId: The marketing email ID
        publishDate: ISO 8601 datetime string for when to send

    Returns:
        dict with scheduling confirmation
    """
    client = get_client()
    try:
        return await client.post(
            f"{_EMAILS}/{emailId}/schedule", json={"publishDate": publishDate}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_emails_clone(
    emailId: str,
    cloneName: str | None = None,
) -> dict:
    """Clone a marketing email.

    Args:
        emailId: The marketing email ID to clone
        cloneName: Optional name for the cloned email

    Returns:
        dict with the cloned marketing email
    """
    client = get_client()
    body: dict = {"id": emailId}
    if cloneName:
        body["cloneName"] = cloneName
    try:
        return await client.post(f"{_EMAILS}/clone", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Single Send (Marketing email to single recipient)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_single_send_email(
    emailId: str,
    message: dict,
    customProperties: dict | None = None,
    contactProperties: dict | None = None,
) -> dict:
    """Send a marketing email to a single recipient. The email must be created in HubSpot first.

    Requires scope: transactional-email.

    Args:
        emailId: The marketing email content ID from HubSpot email tool
        message: Dict with 'to' (required), and optional 'from', 'sendId',
            'replyTo', 'cc', 'bcc'
        customProperties: Template-specific key-value pairs referenced via
            {{ custom.NAME }} in HubL, optional
        contactProperties: Contact property values to set on the contact record, optional

    Returns:
        dict with sendResult, status, statusId, etc.
    """
    client = get_client()
    body: dict = {"emailId": emailId, "message": message}
    if customProperties:
        body["customProperties"] = customProperties
    if contactProperties:
        body["contactProperties"] = contactProperties
    try:
        return await client.post(
            "/marketing/email-campaigns/2026-03/single-send", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Transactional Single Send + SMTP Tokens
# ---------------------------------------------------------------------------
_TRANSACTIONAL = "/marketing/transactional/2026-03"


@mcp.tool()
async def hubspot_transactional_send_email(
    emailId: int,
    message: dict,
    customProperties: dict | None = None,
    contactProperties: dict | None = None,
) -> dict:
    """Send a transactional email (operational, not marketing). Requires transactional email configured in HubSpot.

    Requires scope: transactional-email.

    Args:
        emailId: The transactional email content ID (integer)
        message: Dict with 'to' (required), and optional 'from', 'sendId',
            'replyTo', 'cc', 'bcc'
        customProperties: Template-specific key-value pairs, optional
        contactProperties: Contact property values to set, optional

    Returns:
        dict with sendResult, status, statusId, etc.
    """
    client = get_client()
    body: dict = {"emailId": emailId, "message": message}
    if customProperties:
        body["customProperties"] = customProperties
    if contactProperties:
        body["contactProperties"] = contactProperties
    try:
        return await client.post(f"{_TRANSACTIONAL}/single-email/send", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_smtp_tokens_list() -> dict:
    """List SMTP API tokens for transactional email sending.

    Returns:
        dict with list of SMTP token objects
    """
    client = get_client()
    try:
        return await client.get(f"{_TRANSACTIONAL}/smtp-tokens")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_smtp_tokens_create(
    campaignName: str,
    createdBy: str,
) -> dict:
    """Create a new SMTP API token.

    Tokens expire after 12 months. Password is only returned on creation.
    HubSpot auto-deactivates tokens found publicly on GitHub.

    Args:
        campaignName: Name for the SMTP campaign
        createdBy: Email or identifier of the creator

    Returns:
        dict with token id, password (only shown once), campaignName, etc.
    """
    client = get_client()
    try:
        return await client.post(
            f"{_TRANSACTIONAL}/smtp-tokens",
            json={"campaignName": campaignName, "createdBy": createdBy},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_smtp_tokens_get(
    tokenId: str,
) -> dict:
    """Get a single SMTP API token by ID.

    Args:
        tokenId: The SMTP token ID

    Returns:
        dict with token details (password is NOT returned)
    """
    client = get_client()
    try:
        return await client.get(f"{_TRANSACTIONAL}/smtp-tokens/{tokenId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_smtp_tokens_delete(
    tokenId: str,
) -> dict:
    """Delete an SMTP API token.

    Args:
        tokenId: The SMTP token ID
    """
    client = get_client()
    try:
        await client.delete(f"{_TRANSACTIONAL}/smtp-tokens/{tokenId}")
        return {"deleted": True, "tokenId": tokenId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Marketing Events — /marketing/marketing-events/2026-03
# ---------------------------------------------------------------------------
_MKTG_EVENTS = "/marketing/marketing-events/2026-03"


@mcp.tool()
async def hubspot_marketing_events_list(
    limit: int = 10,
    after: str | None = None,
) -> dict:
    """List marketing events with optional pagination.

    Args:
        limit: Max events to return (default 10)
        after: Pagination cursor from previous response

    Returns:
        dict with 'results' list and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    try:
        return await client.get(_MKTG_EVENTS, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_get(
    objectId: str,
) -> dict:
    """Get a marketing event by its internal object ID.

    Args:
        objectId: The internal HubSpot object ID for the marketing event

    Returns:
        dict with event details
    """
    client = get_client()
    try:
        return await client.get(f"{_MKTG_EVENTS}/{objectId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_create(
    externalAccountId: str,
    externalEventId: str,
    eventName: str,
    eventOrganizer: str,
    eventType: str | None = None,
    startDateTime: str | None = None,
    endDateTime: str | None = None,
    eventUrl: str | None = None,
    eventCancelled: bool | None = None,
) -> dict:
    """Create a marketing event.

    Uses a dual ID system: objectId (internal, any app) vs
    externalEventId + externalAccountId (app-specific).

    Args:
        externalAccountId: Your external account identifier
        externalEventId: Your external event identifier
        eventName: Display name for the event
        eventOrganizer: Name of the event organizer
        eventType: Event type (WEBINAR, CONFERENCE, WORKSHOP, etc.), optional
        startDateTime: Start datetime ISO string, optional
        endDateTime: End datetime ISO string, optional
        eventUrl: URL for the event page, optional
        eventCancelled: Whether the event is cancelled, optional

    Returns:
        dict with the created marketing event
    """
    client = get_client()
    body: dict = {
        "externalAccountId": externalAccountId,
        "externalEventId": externalEventId,
        "eventName": eventName,
        "eventOrganizer": eventOrganizer,
    }
    if eventType:
        body["eventType"] = eventType
    if startDateTime:
        body["startDateTime"] = startDateTime
    if endDateTime:
        body["endDateTime"] = endDateTime
    if eventUrl:
        body["eventUrl"] = eventUrl
    if eventCancelled is not None:
        body["eventCancelled"] = eventCancelled
    try:
        return await client.post(f"{_MKTG_EVENTS}/events", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_update(
    objectId: str,
    properties: dict,
) -> dict:
    """Update a marketing event by internal object ID.

    Args:
        objectId: The internal HubSpot object ID
        properties: Dict of event fields to update (e.g. eventName, eventOrganizer,
            eventType, eventUrl, eventCancelled, startDateTime, endDateTime)

    Returns:
        dict with the updated marketing event
    """
    client = get_client()
    try:
        return await client.patch(f"{_MKTG_EVENTS}/{objectId}", json=properties)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_delete(
    objectId: str,
) -> dict:
    """Delete a marketing event by internal object ID.

    Args:
        objectId: The internal HubSpot object ID
    """
    client = get_client()
    try:
        await client.delete(f"{_MKTG_EVENTS}/{objectId}")
        return {"deleted": True, "objectId": objectId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_search(
    q: str,
) -> dict:
    """Search marketing events by query string.

    Args:
        q: Search query string

    Returns:
        dict with matching marketing events
    """
    client = get_client()
    try:
        return await client.get(
            f"{_MKTG_EVENTS}/events/search", params={"q": q}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_upsert(
    externalEventId: str,
    externalAccountId: str,
    eventName: str | None = None,
    eventOrganizer: str | None = None,
    eventType: str | None = None,
    startDateTime: str | None = None,
    endDateTime: str | None = None,
    eventUrl: str | None = None,
    eventCancelled: bool | None = None,
) -> dict:
    """Create or update a marketing event by external event ID.

    Args:
        externalEventId: Your external event identifier (path parameter)
        externalAccountId: Your external account identifier
        eventName: Display name for the event, optional on update
        eventOrganizer: Event organizer name, optional on update
        eventType: Event type (WEBINAR, CONFERENCE, WORKSHOP, etc.), optional
        startDateTime: Start datetime ISO string, optional
        endDateTime: End datetime ISO string, optional
        eventUrl: URL for the event page, optional
        eventCancelled: Whether the event is cancelled, optional

    Returns:
        dict with the created or updated marketing event
    """
    client = get_client()
    body: dict = {"externalAccountId": externalAccountId}
    if eventName:
        body["eventName"] = eventName
    if eventOrganizer:
        body["eventOrganizer"] = eventOrganizer
    if eventType:
        body["eventType"] = eventType
    if startDateTime:
        body["startDateTime"] = startDateTime
    if endDateTime:
        body["endDateTime"] = endDateTime
    if eventUrl:
        body["eventUrl"] = eventUrl
    if eventCancelled is not None:
        body["eventCancelled"] = eventCancelled
    try:
        return await client.put(
            f"{_MKTG_EVENTS}/events/{externalEventId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_marketing_events_attendance_subscribe(
    externalEventId: str,
    subscriberState: str,
    externalAccountId: str,
    inputs: list[dict],
) -> dict:
    """Register attendees for a marketing event by email.

    Args:
        externalEventId: Your external event identifier
        subscriberState: Attendee state — REGISTERED, ATTENDED, or CANCELLED
        externalAccountId: Your external account identifier
        inputs: List of attendee dicts, each with 'email' and optional
            'contactProperties', 'interactionDateTime', 'properties'

    Returns:
        dict with upsert results
    """
    client = get_client()
    try:
        return await client.post(
            f"{_MKTG_EVENTS}/events/{externalEventId}/{subscriberState}/email-upsert",
            json={"inputs": inputs},
            params={"externalAccountId": externalAccountId},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Forms (Beta) — /marketing/forms/2026-09-beta
# ---------------------------------------------------------------------------
_FORMS = "/marketing/forms/2026-09-beta"


@mcp.tool()
async def hubspot_forms_list(
    limit: int = 10,
    after: str | None = None,
) -> dict:
    """List marketing forms.

    Note: This API version is 2026-09-beta and may have changes.

    Args:
        limit: Max forms to return (default 10)
        after: Pagination cursor from previous response

    Returns:
        dict with 'results' list and optional 'paging'
    """
    client = get_client()
    params: dict = {"limit": limit}
    if after:
        params["after"] = after
    try:
        return await client.get(_FORMS, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forms_get(
    formId: str,
) -> dict:
    """Get a single form by ID.

    Args:
        formId: The form ID

    Returns:
        dict with form definition, fields, configuration, etc.
    """
    client = get_client()
    try:
        return await client.get(f"{_FORMS}/{formId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forms_create(
    name: str,
    formType: str,
    configuration: dict | None = None,
    displayOptions: dict | None = None,
    legalConsentOptions: dict | None = None,
) -> dict:
    """Create a marketing form.

    Args:
        name: Form name
        formType: Form type — 'hubspot' (default editable), 'captured' (external HTML),
            'flow' (pop-up), 'blog_comment' (auto-created)
        configuration: Form configuration dict (language, embedType, etc.), optional
        displayOptions: Display options dict (cssClass, theme, submitButtonText), optional
        legalConsentOptions: Legal consent options dict (type, consentToProcessText, etc.), optional

    Returns:
        dict with the created form definition
    """
    client = get_client()
    body: dict = {"name": name, "formType": formType}
    if configuration:
        body["configuration"] = configuration
    if displayOptions:
        body["displayOptions"] = displayOptions
    if legalConsentOptions:
        body["legalConsentOptions"] = legalConsentOptions
    try:
        return await client.post(_FORMS, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forms_update(
    formId: str,
    properties: dict,
) -> dict:
    """Update a marketing form.

    Args:
        formId: The form ID
        properties: Dict of form fields to update (e.g. name, configuration,
            displayOptions, legalConsentOptions, fieldGroups)

    Returns:
        dict with the updated form definition
    """
    client = get_client()
    try:
        return await client.patch(f"{_FORMS}/{formId}", json=properties)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_forms_delete(
    formId: str,
) -> dict:
    """Delete a marketing form.

    Args:
        formId: The form ID
    """
    client = get_client()
    try:
        await client.delete(f"{_FORMS}/{formId}")
        return {"deleted": True, "formId": formId}
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Communication Preferences (Subscriptions)
# ---------------------------------------------------------------------------
_SUBS = "/communication-preferences/2026-03"


@mcp.tool()
async def hubspot_subscriptions_list() -> dict:
    """List all subscription type definitions.

    Returns:
        dict with subscription definitions (id, name, description, etc.)
    """
    client = get_client()
    try:
        return await client.get(f"{_SUBS}/definitions")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_subscriptions_get_contact_status(
    emailAddress: str,
    channel: str = "EMAIL",
) -> dict:
    """Get subscription preferences for a contact.

    Args:
        emailAddress: The contact's email address (subscriberIdString)
        channel: Communication channel (currently only 'EMAIL' is supported)

    Returns:
        dict with subscription statuses for the contact
    """
    client = get_client()
    try:
        return await client.get(
            f"{_SUBS}/statuses/{emailAddress}", params={"channel": channel}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_subscriptions_update_contact_status(
    emailAddress: str,
    subscriptionId: str,
    statusState: str = "SUBSCRIBED",
    legalBasis: str | None = None,
    explanation: str | None = None,
    channel: str = "EMAIL",
) -> dict:
    """Subscribe or unsubscribe a contact for a specific subscription type.

    Args:
        emailAddress: The contact's email address
        subscriptionId: The subscription type ID
        statusState: SUBSCRIBED or UNSUBSCRIBED (default SUBSCRIBED)
        legalBasis: Legal basis — CONSENT_WITH_NOTICE, LEGITIMATE_INTEREST_PQL,
            or LEGITIMATE_INTEREST_OTHER, optional
        explanation: Explanation for the legal basis, optional
        channel: Communication channel (currently only 'EMAIL'), default EMAIL

    Returns:
        dict with updated subscription status
    """
    client = get_client()
    body: dict = {
        "subscriptionId": subscriptionId,
        "statusState": statusState,
        "channel": channel,
    }
    if legalBasis:
        body["legalBasis"] = legalBasis
    if explanation:
        body["legalBasisExplanation"] = explanation
    try:
        return await client.post(f"{_SUBS}/statuses/{emailAddress}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
