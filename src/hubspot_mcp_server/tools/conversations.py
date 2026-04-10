"""Conversations tool module for the HubSpot MCP Server.

Registers tools for Conversation Threads & Messages, Channels, Channel
Accounts, Inboxes, Actors, Visitor Identification, and Custom Channels.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_CONV_BASE = "/conversations/v3/conversations"
_VISITOR_BASE = "/visitor-identification/2026-03"
_CUSTOM_CH_BASE = "/conversations/custom-channels/2026-03"


# ---------------------------------------------------------------------------
# Conversation Threads
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_conversations_threads_list(
    limit: int | None = None,
    after: str | None = None,
    sort: str | None = None,
    archived: bool | None = None,
) -> dict:
    """List conversation threads.

    Args:
        limit: Maximum number of threads to return
        after: Pagination cursor from previous response
        sort: Sort field (e.g. 'latestMessageTimestamp')
        archived: When True, include archived threads
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    if sort is not None:
        params["sort"] = sort
    if archived is not None:
        params["archived"] = archived
    try:
        return await client.get(
            f"{_CONV_BASE}/threads", params=params or None
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_threads_get(threadId: str) -> dict:
    """Get a single conversation thread by ID.

    Args:
        threadId: The thread ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/threads/{threadId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_threads_update(
    threadId: str,
    status: str | None = None,
) -> dict:
    """Update a conversation thread.

    Args:
        threadId: The thread ID to update
        status: New thread status — OPEN or CLOSED
    """
    client = get_client()
    body: dict = {}
    if status is not None:
        body["status"] = status
    try:
        return await client.patch(
            f"{_CONV_BASE}/threads/{threadId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_threads_delete(threadId: str) -> dict:
    """Archives a thread. Archived threads are permanently deleted after 30 days.

    Args:
        threadId: The thread ID to archive
    """
    client = get_client()
    try:
        await client.delete(f"{_CONV_BASE}/threads/{threadId}")
        return {
            "success": True,
            "message": f"Thread {threadId} archived successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_threads_assign(
    threadId: str,
    actorId: str,
) -> dict:
    """Assign a user to a conversation thread.

    Args:
        threadId: The thread ID to assign
        actorId: The actor to assign — e.g. "A-{userId}" or an email address
    """
    client = get_client()
    body: dict = {"actorId": actorId}
    try:
        return await client.put(
            f"/conversations/conversations/v3/threads/{threadId}/assignee",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_threads_unassign(threadId: str) -> dict:
    """Unassign the current assignee from a conversation thread.

    Args:
        threadId: The thread ID to unassign
    """
    client = get_client()
    try:
        await client.delete(
            f"/conversations/conversations/v3/threads/{threadId}/assignee"
        )
        return {
            "success": True,
            "message": f"Thread {threadId} unassigned successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Conversation Messages
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_conversations_messages_list(
    threadId: str,
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """List messages in a conversation thread.

    Args:
        threadId: The thread ID to list messages for
        limit: Maximum number of messages to return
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
            f"{_CONV_BASE}/threads/{threadId}/messages",
            params=params or None,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_messages_get(
    threadId: str,
    messageId: str,
) -> dict:
    """Get a single message from a conversation thread.

    Args:
        threadId: The thread ID containing the message
        messageId: The message ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(
            f"{_CONV_BASE}/threads/{threadId}/messages/{messageId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_messages_send(
    threadId: str,
    type: str,
    text: str,
    richText: str | None = None,
    senderActorId: str | None = None,
) -> dict:
    """Send a message to a conversation thread. WhatsApp messages are NOT supported via API.

    Args:
        threadId: The thread ID to send the message to
        type: Message type — MESSAGE or COMMENT
        text: Plain text content of the message
        richText: Optional rich text (HTML) content
        senderActorId: Optional actor ID of the sender
    """
    client = get_client()
    body: dict = {"type": type, "text": text}
    if richText is not None:
        body["richText"] = richText
    if senderActorId is not None:
        body["senderActorId"] = senderActorId
    try:
        return await client.post(
            f"{_CONV_BASE}/threads/{threadId}/messages", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Channels & Accounts (read-only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_conversations_channels_list() -> dict:
    """List conversation channels."""
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/channels")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_channels_get(channelId: str) -> dict:
    """Get a single conversation channel by ID.

    Args:
        channelId: The channel ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/channels/{channelId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_channel_accounts_list() -> dict:
    """List channel accounts."""
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/channel-accounts")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_channel_accounts_get(
    channelAccountId: str,
) -> dict:
    """Get a single channel account by ID.

    Args:
        channelAccountId: The channel account ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(
            f"{_CONV_BASE}/channel-accounts/{channelAccountId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Inboxes (read-only)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_conversations_inboxes_list() -> dict:
    """List conversation inboxes."""
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/inboxes")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations_inboxes_get(inboxId: str) -> dict:
    """Get a single inbox by ID.

    Args:
        inboxId: The inbox ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/inboxes/{inboxId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Actors
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_conversations_actors_get(actorId: str) -> dict:
    """Get a conversation actor by ID.

    Actor ID format: "A-{userId}" (Agent), "V-{contactId}" (Visitor),
    "E-{email}" (Email), "I-{appId}" (Integration), "S-hubspot" (System).

    Args:
        actorId: The actor ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_CONV_BASE}/actors/{actorId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Visitor Identification
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_visitor_token_create(
    email: str,
    firstName: str | None = None,
    lastName: str | None = None,
) -> dict:
    """Generate a visitor identification token for authenticated chat widget users.

    Token expires in 12 hours. Requires Professional or Enterprise subscription.

    Args:
        email: Email address of the visitor to identify
        firstName: Optional first name (set on contact if new/unknown)
        lastName: Optional last name (set on contact if new/unknown)
    """
    client = get_client()
    body: dict = {"email": email}
    if firstName is not None:
        body["firstName"] = firstName
    if lastName is not None:
        body["lastName"] = lastName
    try:
        return await client.post(
            f"{_VISITOR_BASE}/tokens/create", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Custom Channels
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_custom_channels_list() -> dict:
    """List custom conversation channels."""
    client = get_client()
    try:
        return await client.get(_CUSTOM_CH_BASE)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_channels_get(channelId: str) -> dict:
    """Get a single custom channel by ID.

    Args:
        channelId: The custom channel ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_CUSTOM_CH_BASE}/{channelId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_channels_create(
    name: str | None = None,
    channelAccountId: str | None = None,
) -> dict:
    """Create a custom conversation channel.

    Args:
        name: Display name for the channel
        channelAccountId: Channel account ID to associate with
    """
    client = get_client()
    body: dict = {}
    if name is not None:
        body["name"] = name
    if channelAccountId is not None:
        body["channelAccountId"] = channelAccountId
    try:
        return await client.post(_CUSTOM_CH_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_channels_update(
    channelId: str,
    name: str | None = None,
) -> dict:
    """Update a custom conversation channel.

    Args:
        channelId: The custom channel ID to update
        name: New display name for the channel
    """
    client = get_client()
    body: dict = {}
    if name is not None:
        body["name"] = name
    try:
        return await client.patch(
            f"{_CUSTOM_CH_BASE}/{channelId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_channels_delete(channelId: str) -> dict:
    """Delete a custom conversation channel.

    Args:
        channelId: The custom channel ID to delete
    """
    client = get_client()
    try:
        await client.delete(f"{_CUSTOM_CH_BASE}/{channelId}")
        return {
            "success": True,
            "message": f"Custom channel {channelId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_custom_channels_messages_send(
    channelId: str,
    channelAccountId: str,
    text: str | None = None,
    attachments: list[dict] | None = None,
    associateWithContactId: str | None = None,
) -> dict:
    """Send a message through a custom channel.

    Args:
        channelId: The custom channel ID to send the message through
        channelAccountId: The channel account ID for the sender
        text: Plain text content of the message
        attachments: List of attachment dicts (file, location, etc.)
        associateWithContactId: Optional contact ID to link the message to
    """
    client = get_client()
    body: dict = {"channelAccountId": channelAccountId}
    if text is not None:
        body["text"] = text
    if attachments is not None:
        body["attachments"] = attachments
    if associateWithContactId is not None:
        body["associateWithContactId"] = associateWithContactId
    try:
        return await client.post(
            f"{_CUSTOM_CH_BASE}/{channelId}/messages", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
