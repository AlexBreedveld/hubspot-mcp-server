"""Consolidated conversations proxy tool for the HubSpot MCP Server.

Replaces individual tools from conversations.py with a single parameterised
``hubspot_conversations`` tool to reduce context-window usage.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_CONV_BASE = "/conversations/v3/conversations"
_VISITOR_BASE = "/visitor-identification/2026-03"
_CUSTOM_CH_BASE = "/conversations/custom-channels/2026-03"


def _params(**kw: object) -> dict | None:
    d = {k: v for k, v in kw.items() if v is not None}
    return d or None


def _err(e: HubSpotError) -> dict:
    return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_conversations(
    resource: str,
    action: str,
    object_id: str | None = None,
    body: dict | None = None,
    limit: int | None = None,
    after: str | None = None,
    thread_id: str | None = None,
    status: str | None = None,
) -> dict:
    """Manage HubSpot conversations: threads, messages, channels, inboxes, actors, and visitors.

    Resources & actions
    -------------------
    threads: list, get, update, delete, assign, unassign
      object_id = threadId. update: status via status param or body.
      assign: body.actorId required. list: limit, after, body.sort, body.archived.
    messages: list, get, send
      thread_id required. object_id = messageId for get.
      send: body with type (MESSAGE/COMMENT), text, optional richText, senderActorId.
    channels: list, get
      object_id = channelId for get.
    channel_accounts: list, get
      object_id = channelAccountId for get.
    inboxes: list, get
      object_id = inboxId for get.
    actors: get
      object_id = actorId (e.g. "A-{userId}", "V-{contactId}").
    visitors: create_token
      body with email (required), optional firstName, lastName. Returns 12h token.
    custom_channels: list, get, create, update, delete, send_message
      object_id = channelId. send_message: body with channelAccountId, text, etc.

    Examples:
      hubspot_conversations(resource="threads", action="list", limit=10)
      hubspot_conversations(resource="messages", action="send",
        thread_id="123", body={"type": "MESSAGE", "text": "Hello"})
    """
    client = get_client()
    resource = resource.lower().strip()
    action = action.lower().strip()

    try:
        # ---- Threads ----
        if resource == "threads":
            if action == "list":
                p: dict = {}
                if limit is not None:
                    p["limit"] = limit
                if after is not None:
                    p["after"] = after
                if body:
                    if "sort" in body:
                        p["sort"] = body["sort"]
                    if "archived" in body:
                        p["archived"] = body["archived"]
                return await client.get(f"{_CONV_BASE}/threads", params=p or None)
            if action == "get":
                if not object_id:
                    return {"error": "object_id (threadId) required for threads/get"}
                return await client.get(f"{_CONV_BASE}/threads/{object_id}")
            if action == "update":
                if not object_id:
                    return {"error": "object_id (threadId) required for threads/update"}
                update_body: dict = body.copy() if body else {}
                if status is not None:
                    update_body["status"] = status
                return await client.patch(f"{_CONV_BASE}/threads/{object_id}", json=update_body)
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (threadId) required for threads/delete"}
                await client.delete(f"{_CONV_BASE}/threads/{object_id}")
                return {"success": True, "message": f"Thread {object_id} archived"}
            if action == "assign":
                if not object_id:
                    return {"error": "object_id (threadId) required for threads/assign"}
                if not body or "actorId" not in body:
                    return {"error": "body.actorId required for threads/assign"}
                return await client.put(
                    f"/conversations/conversations/v3/threads/{object_id}/assignee",
                    json={"actorId": body["actorId"]},
                )
            if action == "unassign":
                if not object_id:
                    return {"error": "object_id (threadId) required for threads/unassign"}
                await client.delete(
                    f"/conversations/conversations/v3/threads/{object_id}/assignee"
                )
                return {"success": True, "message": f"Thread {object_id} unassigned"}

        # ---- Messages ----
        elif resource == "messages":
            tid = thread_id or object_id
            if action == "list":
                if not tid:
                    return {"error": "thread_id required for messages/list"}
                return await client.get(
                    f"{_CONV_BASE}/threads/{tid}/messages",
                    params=_params(limit=limit, after=after),
                )
            if action == "get":
                if not thread_id:
                    return {"error": "thread_id required for messages/get"}
                if not object_id:
                    return {"error": "object_id (messageId) required for messages/get"}
                return await client.get(
                    f"{_CONV_BASE}/threads/{thread_id}/messages/{object_id}"
                )
            if action == "send":
                if not tid:
                    return {"error": "thread_id required for messages/send"}
                if not body or "type" not in body or "text" not in body:
                    return {"error": "body must contain 'type' and 'text' for messages/send"}
                return await client.post(
                    f"{_CONV_BASE}/threads/{tid}/messages", json=body,
                )

        # ---- Channels ----
        elif resource == "channels":
            if action == "list":
                return await client.get(f"{_CONV_BASE}/channels")
            if action == "get":
                if not object_id:
                    return {"error": "object_id (channelId) required for channels/get"}
                return await client.get(f"{_CONV_BASE}/channels/{object_id}")

        # ---- Channel Accounts ----
        elif resource == "channel_accounts":
            if action == "list":
                return await client.get(f"{_CONV_BASE}/channel-accounts")
            if action == "get":
                if not object_id:
                    return {"error": "object_id (channelAccountId) required for channel_accounts/get"}
                return await client.get(f"{_CONV_BASE}/channel-accounts/{object_id}")

        # ---- Inboxes ----
        elif resource == "inboxes":
            if action == "list":
                return await client.get(f"{_CONV_BASE}/inboxes")
            if action == "get":
                if not object_id:
                    return {"error": "object_id (inboxId) required for inboxes/get"}
                return await client.get(f"{_CONV_BASE}/inboxes/{object_id}")

        # ---- Actors ----
        elif resource == "actors":
            if action == "get":
                if not object_id:
                    return {"error": "object_id (actorId) required for actors/get"}
                return await client.get(f"{_CONV_BASE}/actors/{object_id}")

        # ---- Visitor Identification ----
        elif resource == "visitors":
            if action == "create_token":
                if not body or "email" not in body:
                    return {"error": "body.email required for visitors/create_token"}
                return await client.post(f"{_VISITOR_BASE}/tokens/create", json=body)

        # ---- Custom Channels ----
        elif resource == "custom_channels":
            if action == "list":
                return await client.get(_CUSTOM_CH_BASE)
            if action == "get":
                if not object_id:
                    return {"error": "object_id (channelId) required for custom_channels/get"}
                return await client.get(f"{_CUSTOM_CH_BASE}/{object_id}")
            if action == "create":
                return await client.post(_CUSTOM_CH_BASE, json=body or {})
            if action == "update":
                if not object_id:
                    return {"error": "object_id (channelId) required for custom_channels/update"}
                return await client.patch(f"{_CUSTOM_CH_BASE}/{object_id}", json=body or {})
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (channelId) required for custom_channels/delete"}
                await client.delete(f"{_CUSTOM_CH_BASE}/{object_id}")
                return {"success": True, "message": f"Custom channel {object_id} deleted"}
            if action == "send_message":
                if not object_id:
                    return {"error": "object_id (channelId) required for custom_channels/send_message"}
                if not body or "channelAccountId" not in body:
                    return {"error": "body.channelAccountId required for send_message"}
                return await client.post(
                    f"{_CUSTOM_CH_BASE}/{object_id}/messages", json=body,
                )

        else:
            return {
                "error": f"Unknown resource '{resource}'. "
                "Valid: threads, messages, channels, channel_accounts, inboxes, "
                "actors, visitors, custom_channels"
            }

        return {
            "error": f"Unknown action '{action}' for resource '{resource}'. "
            "Check the docstring for valid actions."
        }

    except HubSpotError as e:
        return _err(e)
