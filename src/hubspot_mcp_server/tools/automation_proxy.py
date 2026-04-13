"""Consolidated automation proxy tool for the HubSpot MCP Server.

Replaces individual tools from automation.py and events.py with a single
parameterised ``hubspot_automation`` tool to reduce context-window usage.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_SEQ_BASE = "/automation/sequences/2026-03"
_FLOW_BASE = "/automation/v4/flows"
_ACTIONS_BASE = "/automation/actions/2026-03"
_CALLBACKS_BASE = "/automation/actions/callbacks/2026-03"
_OCCURRENCES = "/events/event-occurrences/2026-03"
_EVENTS = "/events/2026-03"
_DEFS = f"{_EVENTS}/event-definitions"


def _params(**kw: object) -> dict | None:
    """Build a query-param dict, dropping None values."""
    d = {k: v for k, v in kw.items() if v is not None}
    return d or None


def _err(e: HubSpotError) -> dict:
    return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_automation(
    resource: str,
    action: str,
    object_id: str | None = None,
    body: dict | None = None,
    contact_email: str | None = None,
    contact_id: str | None = None,
    limit: int | None = None,
    after: str | None = None,
    event_name: str | None = None,
    occurred_at: str | None = None,
    properties: dict | None = None,
) -> dict:
    """Manage HubSpot automation: workflows, custom workflow actions, sequences, and events.

    Resources & actions
    -------------------
    workflows: list, get, create, update, delete, batch_read
      object_id = flowId for get/update/delete. body for create/update
      (keys: type, name, actions, enrollmentCriteria). batch_read: body.inputs=[{id:...}].
    workflow_actions: list, get, create, update, delete
      object_id = "appId" or "appId/definitionId". body for create/update.
    workflow_action_functions: list, upsert, delete
      object_id = "appId/definitionId/functionType". body.functionSource for upsert.
    workflow_action_callbacks: complete, batch_complete
      object_id = callbackId (complete). body for both.
    sequences: list, get, enroll, get_enrollment
      object_id = sequenceId. body.userId required. enroll: body has contactId,
      senderEmail, sequenceId.
    events: list_occurrences, list_types, send, send_batch
      event_name for send. contact_email/contact_id to identify contact.
    event_definitions: list, get, create, update, delete
      event_name or object_id = event name. body for create (name, label, primaryObject).
    event_properties: create, update, delete
      event_name + object_id = propertyName. body for create/update.

    Examples:
      hubspot_automation(resource="workflows", action="list", limit=5)
      hubspot_automation(resource="events", action="send",
        event_name="pe12345_signup", contact_email="a@b.com",
        properties={"plan": "pro"})
    """
    client = get_client()
    resource = resource.lower().strip()
    action = action.lower().strip()

    try:
        # ---- Workflows ----
        if resource == "workflows":
            if action == "list":
                return await client.get(_FLOW_BASE, params=_params(limit=limit, after=after))
            if action == "get":
                if not object_id:
                    return {"error": "object_id (flowId) is required for workflows/get"}
                return await client.get(f"{_FLOW_BASE}/{object_id}")
            if action == "create":
                return await client.post(_FLOW_BASE, json=body or {})
            if action == "update":
                if not object_id:
                    return {"error": "object_id (flowId) is required for workflows/update"}
                return await client.put(f"{_FLOW_BASE}/{object_id}", json=body or {})
            if action == "delete":
                if not object_id:
                    return {"error": "object_id (flowId) is required for workflows/delete"}
                await client.delete(f"{_FLOW_BASE}/{object_id}")
                return {"success": True, "message": f"Workflow {object_id} deleted"}
            if action == "batch_read":
                return await client.post(f"{_FLOW_BASE}/batch/read", json=body or {})

        # ---- Workflow Actions ----
        elif resource == "workflow_actions":
            parts = (object_id or "").split("/", 1)
            app_id = parts[0] if parts[0] else None
            def_id = parts[1] if len(parts) > 1 else None

            if action == "list":
                if not app_id:
                    return {"error": "object_id (appId) required for workflow_actions/list"}
                return await client.get(f"{_ACTIONS_BASE}/{app_id}")
            if action == "get":
                if not app_id or not def_id:
                    return {"error": "object_id must be 'appId/definitionId' for workflow_actions/get"}
                return await client.get(f"{_ACTIONS_BASE}/{app_id}/{def_id}")
            if action == "create":
                if not app_id:
                    return {"error": "object_id (appId) required for workflow_actions/create"}
                return await client.post(f"{_ACTIONS_BASE}/{app_id}", json=body or {})
            if action == "update":
                if not app_id or not def_id:
                    return {"error": "object_id must be 'appId/definitionId' for workflow_actions/update"}
                return await client.patch(f"{_ACTIONS_BASE}/{app_id}/{def_id}", json=body or {})
            if action == "delete":
                if not app_id or not def_id:
                    return {"error": "object_id must be 'appId/definitionId' for workflow_actions/delete"}
                await client.delete(f"{_ACTIONS_BASE}/{app_id}/{def_id}")
                return {"success": True, "message": f"Action {def_id} deleted"}

        # ---- Workflow Action Functions ----
        elif resource == "workflow_action_functions":
            # object_id = "appId/definitionId/functionType"
            parts = (object_id or "").split("/", 2)
            app_id = parts[0] if len(parts) > 0 and parts[0] else None
            def_id = parts[1] if len(parts) > 1 else None
            func_type = parts[2] if len(parts) > 2 else None

            if action == "list":
                if not app_id or not def_id:
                    return {"error": "object_id must be 'appId/definitionId' for action_functions/list"}
                return await client.get(f"{_ACTIONS_BASE}/{app_id}/{def_id}/functions")
            if action == "upsert":
                if not app_id or not def_id or not func_type:
                    return {"error": "object_id must be 'appId/definitionId/functionType' for upsert"}
                return await client.put(
                    f"{_ACTIONS_BASE}/{app_id}/{def_id}/functions/{func_type}",
                    json=body or {},
                )
            if action == "delete":
                if not app_id or not def_id or not func_type:
                    return {"error": "object_id must be 'appId/definitionId/functionType' for delete"}
                await client.delete(f"{_ACTIONS_BASE}/{app_id}/{def_id}/functions/{func_type}")
                return {"success": True, "message": f"Function {func_type} deleted from action {def_id}"}

        # ---- Workflow Action Callbacks ----
        elif resource == "workflow_action_callbacks":
            if action == "complete":
                if not object_id:
                    return {"error": "object_id (callbackId) required for callbacks/complete"}
                return await client.post(f"{_CALLBACKS_BASE}/{object_id}/complete", json=body or {})
            if action == "batch_complete":
                return await client.post(f"{_CALLBACKS_BASE}/complete", json=body or {})

        # ---- Sequences ----
        elif resource == "sequences":
            user_id = (body or {}).get("userId")
            if action == "list":
                if not user_id:
                    return {"error": "body.userId is required for sequences/list"}
                return await client.get(
                    _SEQ_BASE, params=_params(userId=user_id, limit=limit, after=after),
                )
            if action == "get":
                if not object_id:
                    return {"error": "object_id (sequenceId) required for sequences/get"}
                if not user_id:
                    return {"error": "body.userId is required for sequences/get"}
                return await client.get(f"{_SEQ_BASE}/{object_id}", params={"userId": user_id})
            if action == "enroll":
                if not user_id:
                    return {"error": "body.userId is required for sequences/enroll"}
                enroll_body = {k: v for k, v in (body or {}).items() if k != "userId"}
                return await client.post(
                    f"{_SEQ_BASE}/enrollments", params={"userId": user_id}, json=enroll_body,
                )
            if action == "get_enrollment":
                cid = contact_id or object_id
                if not cid:
                    return {"error": "contact_id or object_id (contactId) required for get_enrollment"}
                return await client.get(f"{_SEQ_BASE}/enrollments/contact/{cid}")

        # ---- Events ----
        elif resource == "events":
            if action == "list_occurrences":
                return await client.get(
                    _OCCURRENCES,
                    params=_params(
                        eventType=event_name, objectId=object_id, limit=limit, after=after,
                    ),
                )
            if action == "list_types":
                return await client.get(f"{_OCCURRENCES}/event-types")
            if action == "send":
                if not event_name:
                    return {"error": "event_name is required for events/send"}
                ev_body: dict = {"eventName": event_name}
                if contact_email:
                    ev_body["email"] = contact_email
                if contact_id:
                    ev_body["objectId"] = contact_id
                if occurred_at:
                    ev_body["occurredAt"] = occurred_at
                if properties:
                    ev_body["properties"] = properties
                await client.post(f"{_EVENTS}/send", json=ev_body)
                return {"sent": True, "eventName": event_name}
            if action == "send_batch":
                if not body or "inputs" not in body:
                    return {"error": "body.inputs is required for events/send_batch"}
                await client.post(f"{_EVENTS}/send/batch", json=body)
                return {"sent": True, "count": len(body["inputs"])}

        # ---- Event Definitions ----
        elif resource == "event_definitions":
            ename = event_name or object_id
            if action == "list":
                return await client.get(_DEFS, params=_params(limit=limit, after=after))
            if action == "get":
                if not ename:
                    return {"error": "event_name or object_id required for event_definitions/get"}
                return await client.get(f"{_DEFS}/{ename}")
            if action == "create":
                return await client.post(_DEFS, json=body or {})
            if action == "update":
                if not ename:
                    return {"error": "event_name or object_id required for event_definitions/update"}
                return await client.patch(f"{_DEFS}/{ename}", json=body or {})
            if action == "delete":
                if not ename:
                    return {"error": "event_name or object_id required for event_definitions/delete"}
                await client.delete(f"{_DEFS}/{ename}")
                return {"deleted": True, "eventName": ename}

        # ---- Event Properties ----
        elif resource == "event_properties":
            ename = event_name
            prop_name = object_id
            if action == "create":
                if not ename:
                    return {"error": "event_name required for event_properties/create"}
                return await client.post(f"{_DEFS}/{ename}/property", json=body or {})
            if action == "update":
                if not ename or not prop_name:
                    return {"error": "event_name and object_id (propertyName) required for event_properties/update"}
                return await client.patch(f"{_DEFS}/{ename}/property/{prop_name}", json=body or {})
            if action == "delete":
                if not ename or not prop_name:
                    return {"error": "event_name and object_id (propertyName) required for event_properties/delete"}
                await client.delete(f"{_DEFS}/{ename}/property/{prop_name}")
                return {"deleted": True, "eventName": ename, "propertyName": prop_name}

        else:
            return {
                "error": f"Unknown resource '{resource}'. "
                "Valid: workflows, workflow_actions, workflow_action_functions, "
                "workflow_action_callbacks, sequences, events, event_definitions, "
                "event_properties"
            }

        return {
            "error": f"Unknown action '{action}' for resource '{resource}'. "
            "Check the docstring for valid actions."
        }

    except HubSpotError as e:
        return _err(e)
