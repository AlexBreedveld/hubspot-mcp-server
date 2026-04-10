"""CRM Extensions — Timeline Events, Calling Extensions, Video Conferencing, CRM Cards, Feature Flags, App Uninstalls.

Provides tools for managing HubSpot CRM extension APIs including timeline
event creation, calling SDK settings, video conferencing settings, legacy CRM
cards, feature flags for public apps, and app uninstallation.
"""

from __future__ import annotations

from typing import Any

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

# ---------------------------------------------------------------------------
# Timeline Events
# ---------------------------------------------------------------------------

_TIMELINE_BASE = "/integrators/timeline/2026-03"


@mcp.tool()
async def hubspot_timeline_events_create(
    eventTypeName: str,
    objectId: str | None = None,
    email: str | None = None,
    objectTypeFullyQualifiedName: str | None = None,
    properties: dict[str, Any] | None = None,
    extraData: dict[str, Any] | None = None,
    timestamp: str | None = None,
) -> dict[str, Any]:
    """Create a single timeline event.

    Requires an OAuth access token — private app tokens and developer API
    keys are **not** supported.  ``eventTypeName`` must be a developer-
    qualified symbol (e.g. ``{projectName}.{developerSymbol}``).

    Args:
        eventTypeName: Developer-qualified event type symbol.
        objectId: ID of the CRM object to associate the event with.
        email: Contact email (alternative to objectId for contacts).
        objectTypeFullyQualifiedName: Fully qualified CRM object type name.
        properties: Token/property values for the event template.
        extraData: Arbitrary extra data stored with the event.
        timestamp: ISO-8601 timestamp for the event (defaults to now).
    """
    body: dict[str, Any] = {"eventTypeName": eventTypeName}
    if objectId is not None:
        body["objectId"] = objectId
    if email is not None:
        body["email"] = email
    if objectTypeFullyQualifiedName is not None:
        body["objectTypeFullyQualifiedName"] = objectTypeFullyQualifiedName
    if properties is not None:
        body["properties"] = properties
    if extraData is not None:
        body["extraData"] = extraData
    if timestamp is not None:
        body["timestamp"] = timestamp
    try:
        client = get_client()
        return await client.post(f"{_TIMELINE_BASE}/events", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_timeline_events_batch_create(
    inputs: list[dict[str, Any]],
) -> dict[str, Any]:
    """Create multiple timeline events in a single batch request.

    Each element of *inputs* should be a timeline event object containing at
    minimum ``eventTypeName`` plus optional fields such as ``objectId``,
    ``email``, ``properties``, ``extraData``, and ``timestamp``.

    Requires an OAuth access token.

    Args:
        inputs: List of timeline event objects.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_TIMELINE_BASE}/events/batch", json={"inputs": inputs}
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Calling Extensions
# ---------------------------------------------------------------------------

_CALLING_BASE = "/crm/extensions/calling/2026-03"


@mcp.tool()
async def hubspot_calling_settings_get(appId: str) -> dict[str, Any]:
    """Get the calling extension settings for an app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_CALLING_BASE}/{appId}/settings")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_settings_create(
    appId: str,
    name: str,
    url: str,
    height: int | None = None,
    width: int | None = None,
    isReady: bool | None = None,
    supportsInboundCalling: bool | None = None,
    supportsCustomObjects: bool | None = None,
) -> dict[str, Any]:
    """Create calling extension settings for an app.

    Args:
        appId: The HubSpot app ID.
        name: Display name for the calling provider.
        url: URL of the calling widget.
        height: Height of the calling widget in pixels.
        width: Width of the calling widget in pixels.
        isReady: Whether the app is ready for production use.
        supportsInboundCalling: Whether inbound calling is supported.
        supportsCustomObjects: Whether custom object associations are supported.
    """
    body: dict[str, Any] = {"name": name, "url": url}
    if height is not None:
        body["height"] = height
    if width is not None:
        body["width"] = width
    if isReady is not None:
        body["isReady"] = isReady
    if supportsInboundCalling is not None:
        body["supportsInboundCalling"] = supportsInboundCalling
    if supportsCustomObjects is not None:
        body["supportsCustomObjects"] = supportsCustomObjects
    try:
        client = get_client()
        return await client.post(f"{_CALLING_BASE}/{appId}/settings", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_settings_update(
    appId: str,
    name: str | None = None,
    url: str | None = None,
    height: int | None = None,
    width: int | None = None,
    isReady: bool | None = None,
    supportsInboundCalling: bool | None = None,
    supportsCustomObjects: bool | None = None,
) -> dict[str, Any]:
    """Update calling extension settings for an app.

    Args:
        appId: The HubSpot app ID.
        name: Display name for the calling provider.
        url: URL of the calling widget.
        height: Height of the calling widget in pixels.
        width: Width of the calling widget in pixels.
        isReady: Whether the app is ready for production use.
        supportsInboundCalling: Whether inbound calling is supported.
        supportsCustomObjects: Whether custom object associations are supported.
    """
    body: dict[str, Any] = {}
    if name is not None:
        body["name"] = name
    if url is not None:
        body["url"] = url
    if height is not None:
        body["height"] = height
    if width is not None:
        body["width"] = width
    if isReady is not None:
        body["isReady"] = isReady
    if supportsInboundCalling is not None:
        body["supportsInboundCalling"] = supportsInboundCalling
    if supportsCustomObjects is not None:
        body["supportsCustomObjects"] = supportsCustomObjects
    try:
        client = get_client()
        return await client.patch(f"{_CALLING_BASE}/{appId}/settings", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_settings_delete(appId: str) -> dict[str, Any]:
    """Delete calling extension settings for an app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_CALLING_BASE}/{appId}/settings")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# -- Recording settings -----------------------------------------------------


@mcp.tool()
async def hubspot_calling_recording_settings_get(appId: str) -> dict[str, Any]:
    """Get the recording settings for a calling extension app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_CALLING_BASE}/{appId}/settings/recording")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_recording_settings_create(
    appId: str,
    urlToRetrieveAuthedRecording: str | None = None,
) -> dict[str, Any]:
    """Create recording settings for a calling extension app.

    Args:
        appId: The HubSpot app ID.
        urlToRetrieveAuthedRecording: URL HubSpot calls to retrieve an
            authenticated recording URL.
    """
    body: dict[str, Any] = {}
    if urlToRetrieveAuthedRecording is not None:
        body["urlToRetrieveAuthedRecording"] = urlToRetrieveAuthedRecording
    try:
        client = get_client()
        return await client.post(
            f"{_CALLING_BASE}/{appId}/settings/recording", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_recording_settings_update(
    appId: str,
    urlToRetrieveAuthedRecording: str | None = None,
) -> dict[str, Any]:
    """Update recording settings for a calling extension app.

    Args:
        appId: The HubSpot app ID.
        urlToRetrieveAuthedRecording: URL HubSpot calls to retrieve an
            authenticated recording URL.
    """
    body: dict[str, Any] = {}
    if urlToRetrieveAuthedRecording is not None:
        body["urlToRetrieveAuthedRecording"] = urlToRetrieveAuthedRecording
    try:
        client = get_client()
        return await client.patch(
            f"{_CALLING_BASE}/{appId}/settings/recording", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# -- Inbound call & recording readiness -------------------------------------


@mcp.tool()
async def hubspot_calling_inbound_call(
    callStartedTimestamp: int,
    createEngagement: bool,
    durationSeconds: int,
    externalCallId: str,
    finalCallStatus: str,
    fromNumber: str,
    toNumber: str,
    userId: int,
) -> dict[str, Any]:
    """Submit completed inbound call details to HubSpot.

    Args:
        callStartedTimestamp: Unix timestamp (ms) when the call started.
        createEngagement: Whether to create a CRM engagement for the call.
        durationSeconds: Duration of the call in seconds.
        externalCallId: Unique call ID from the external system.
        finalCallStatus: Final status of the call (e.g. COMPLETED, NO_ANSWER).
        fromNumber: Caller phone number.
        toNumber: Recipient phone number.
        userId: HubSpot user ID that received the call.
    """
    body: dict[str, Any] = {
        "callStartedTimestamp": callStartedTimestamp,
        "createEngagement": createEngagement,
        "durationSeconds": durationSeconds,
        "externalCallId": externalCallId,
        "finalCallStatus": finalCallStatus,
        "fromNumber": fromNumber,
        "toNumber": toNumber,
        "userId": userId,
    }
    try:
        client = get_client()
        return await client.post(f"{_CALLING_BASE}/inbound-call", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_calling_mark_recording_ready(
    engagementId: int,
) -> dict[str, Any]:
    """Mark a call recording as ready for playback.

    Args:
        engagementId: The CRM engagement ID for the call.
    """
    try:
        client = get_client()
        return await client.post(
            f"{_CALLING_BASE}/recordings/ready",
            json={"engagementId": engagementId},
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Video Conferencing Extension
# ---------------------------------------------------------------------------

_VIDEO_BASE = "/crm/v3/extensions/videoconferencing"


@mcp.tool()
async def hubspot_video_conferencing_settings_get(
    appId: str,
) -> dict[str, Any]:
    """Get video conferencing extension settings for an app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_VIDEO_BASE}/settings/{appId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_video_conferencing_settings_upsert(
    appId: str,
    createMeetingUrl: str,
    updateMeetingUrl: str | None = None,
    deleteMeetingUrl: str | None = None,
    fetchAccountsUri: str | None = None,
    userVerifyUrl: str | None = None,
) -> dict[str, Any]:
    """Create or update video conferencing extension settings for an app.

    All webhook URLs must use HTTPS.

    Args:
        appId: The HubSpot app ID.
        createMeetingUrl: Webhook URL called when a meeting is created (required).
        updateMeetingUrl: Webhook URL called when a meeting is updated.
        deleteMeetingUrl: Webhook URL called when a meeting is deleted.
        fetchAccountsUri: URL to fetch connected accounts.
        userVerifyUrl: URL to verify user identity.
    """
    body: dict[str, Any] = {"createMeetingUrl": createMeetingUrl}
    if updateMeetingUrl is not None:
        body["updateMeetingUrl"] = updateMeetingUrl
    if deleteMeetingUrl is not None:
        body["deleteMeetingUrl"] = deleteMeetingUrl
    if fetchAccountsUri is not None:
        body["fetchAccountsUri"] = fetchAccountsUri
    if userVerifyUrl is not None:
        body["userVerifyUrl"] = userVerifyUrl
    try:
        client = get_client()
        return await client.put(f"{_VIDEO_BASE}/settings/{appId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_video_conferencing_settings_delete(
    appId: str,
) -> dict[str, Any]:
    """Delete video conferencing extension settings for an app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_VIDEO_BASE}/settings/{appId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# CRM Cards (DEPRECATED)
# ---------------------------------------------------------------------------

_CARDS_BASE = "/crm/v3/extensions/cards-dev"


@mcp.tool()
async def hubspot_crm_cards_list(appId: str) -> dict[str, Any]:
    """List all CRM cards for an app.

    ⚠️ DEPRECATED: Legacy CRM cards are no longer supported as of June 16,
    2025 and will be officially removed Oct 31, 2026.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_CARDS_BASE}/{appId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_cards_get(appId: str, cardId: str) -> dict[str, Any]:
    """Get a single CRM card by ID.

    ⚠️ DEPRECATED: Legacy CRM cards are no longer supported.

    Args:
        appId: The HubSpot app ID.
        cardId: The CRM card ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_CARDS_BASE}/{appId}/{cardId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_cards_create(
    appId: str,
    title: str,
    fetch: dict[str, Any] | None = None,
    display: dict[str, Any] | None = None,
    actions: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Create a CRM card for an app.

    ⚠️ DEPRECATED: Legacy CRM cards are no longer supported.

    Args:
        appId: The HubSpot app ID.
        title: Title of the CRM card.
        fetch: Fetch configuration (targetUrl, objectTypes, etc.).
        display: Display configuration for card properties.
        actions: Action configuration (IFRAME, ACTION_HOOK, etc.).
    """
    body: dict[str, Any] = {"title": title}
    if fetch is not None:
        body["fetch"] = fetch
    if display is not None:
        body["display"] = display
    if actions is not None:
        body["actions"] = actions
    try:
        client = get_client()
        return await client.post(f"{_CARDS_BASE}/{appId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_cards_update(
    appId: str,
    cardId: str,
    title: str | None = None,
    fetch: dict[str, Any] | None = None,
    display: dict[str, Any] | None = None,
    actions: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Update a CRM card.

    ⚠️ DEPRECATED: Legacy CRM cards are no longer supported.

    Args:
        appId: The HubSpot app ID.
        cardId: The CRM card ID.
        title: Updated title.
        fetch: Updated fetch configuration.
        display: Updated display configuration.
        actions: Updated action configuration.
    """
    body: dict[str, Any] = {}
    if title is not None:
        body["title"] = title
    if fetch is not None:
        body["fetch"] = fetch
    if display is not None:
        body["display"] = display
    if actions is not None:
        body["actions"] = actions
    try:
        client = get_client()
        return await client.patch(f"{_CARDS_BASE}/{appId}/{cardId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_crm_cards_delete(appId: str, cardId: str) -> dict[str, Any]:
    """Delete a CRM card.

    ⚠️ DEPRECATED: Legacy CRM cards are no longer supported.

    Args:
        appId: The HubSpot app ID.
        cardId: The CRM card ID.
    """
    try:
        client = get_client()
        return await client.delete(f"{_CARDS_BASE}/{appId}/{cardId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Feature Flags
# ---------------------------------------------------------------------------

_FLAGS_BASE = "/feature-flags/v3"


@mcp.tool()
async def hubspot_feature_flags_list(appId: str) -> dict[str, Any]:
    """List all feature flags for an app.

    Args:
        appId: The HubSpot app ID.
    """
    try:
        client = get_client()
        return await client.get(f"{_FLAGS_BASE}/{appId}/flags/all")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_get(
    appId: str, flagName: str,
) -> dict[str, Any]:
    """Get a single feature flag by name.

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
    """
    try:
        client = get_client()
        return await client.get(f"{_FLAGS_BASE}/{appId}/flags/{flagName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_set(
    appId: str,
    flagName: str,
    defaultState: str | None = None,
    overrideState: str | None = None,
) -> dict[str, Any]:
    """Set (create or update) a feature flag for an app.

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
        defaultState: Default state of the flag.
        overrideState: Override state of the flag.
    """
    body: dict[str, Any] = {}
    if defaultState is not None:
        body["defaultState"] = defaultState
    if overrideState is not None:
        body["overrideState"] = overrideState
    try:
        client = get_client()
        return await client.put(
            f"{_FLAGS_BASE}/{appId}/flags/{flagName}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_delete(
    appId: str, flagName: str,
) -> dict[str, Any]:
    """Delete a feature flag.

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
    """
    try:
        client = get_client()
        return await client.delete(f"{_FLAGS_BASE}/{appId}/flags/{flagName}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_portal_get(
    appId: str, flagName: str, portalId: str,
) -> dict[str, Any]:
    """Get the state of a feature flag for a specific portal (account).

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
        portalId: The HubSpot portal (account) ID.
    """
    try:
        client = get_client()
        return await client.get(
            f"{_FLAGS_BASE}/{appId}/flags/{flagName}/portals/{portalId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_portal_set(
    appId: str,
    flagName: str,
    portalId: str,
    flagState: str | None = None,
) -> dict[str, Any]:
    """Set the state of a feature flag for a specific portal (account).

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
        portalId: The HubSpot portal (account) ID.
        flagState: The flag state to set for this portal.
    """
    body: dict[str, Any] = {}
    if flagState is not None:
        body["flagState"] = flagState
    try:
        client = get_client()
        return await client.put(
            f"{_FLAGS_BASE}/{appId}/flags/{flagName}/portals/{portalId}",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_feature_flags_portal_delete(
    appId: str, flagName: str, portalId: str,
) -> dict[str, Any]:
    """Delete a feature flag override for a specific portal (account).

    Args:
        appId: The HubSpot app ID.
        flagName: The feature flag name.
        portalId: The HubSpot portal (account) ID.
    """
    try:
        client = get_client()
        return await client.delete(
            f"{_FLAGS_BASE}/{appId}/flags/{flagName}/portals/{portalId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# App Uninstalls
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_app_uninstall() -> dict[str, Any]:
    """Remotely uninstall a HubSpot app.

    Requires an OAuth access token — private app tokens are not supported.
    The app to uninstall is determined by the OAuth token used.
    """
    try:
        client = get_client()
        return await client.delete("/appinstalls/v3/external-install")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
