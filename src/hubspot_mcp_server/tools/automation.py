"""Automation tool module for the HubSpot MCP Server.

Registers tools for Sequences, Workflows (Automation V4), Custom Workflow
Actions (Actions V4), and action callback management.
"""

from __future__ import annotations

from hubspot_mcp_server.client import HubSpotError, get_client
from hubspot_mcp_server.server import mcp

_SEQ_BASE = "/automation/sequences/2026-03"
_FLOW_BASE = "/automation/v4/flows"
_ACTIONS_BASE = "/automation/actions/2026-03"
_CALLBACKS_BASE = "/automation/actions/callbacks/2026-03"


# ---------------------------------------------------------------------------
# Sequences
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_sequences_list(
    userId: str,
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """List sequences. userId is required. Requires Sales Hub Pro/Enterprise seat.

    Args:
        userId: HubSpot user ID (required for sequence operations)
        limit: Maximum number of sequences to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {"userId": userId}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(_SEQ_BASE, params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_sequences_get(
    sequenceId: str,
    userId: str,
) -> dict:
    """Get a single sequence by ID.

    Args:
        sequenceId: The ID of the sequence to retrieve
        userId: HubSpot user ID (required for sequence operations)
    """
    client = get_client()
    params: dict = {"userId": userId}
    try:
        return await client.get(f"{_SEQ_BASE}/{sequenceId}", params=params)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_sequences_enroll_contact(
    userId: str,
    contactId: str,
    sequenceId: str,
    senderEmail: str,
    senderAliasAddress: str | None = None,
) -> dict:
    """Enroll a contact in a sequence.

    Limit: 1000 enrollments per portal inbox per day.
    Requires automation.sequences.enrollments.write scope.

    Args:
        userId: HubSpot user ID performing the enrollment
        contactId: The contact ID to enroll
        sequenceId: The sequence to enroll the contact in
        senderEmail: Email address of the sender
        senderAliasAddress: Optional sender alias email address
    """
    client = get_client()
    params: dict = {"userId": userId}
    body: dict = {
        "contactId": contactId,
        "sequenceId": sequenceId,
        "senderEmail": senderEmail,
    }
    if senderAliasAddress is not None:
        body["senderAliasAddress"] = senderAliasAddress
    try:
        return await client.post(
            f"{_SEQ_BASE}/enrollments", params=params, json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_sequences_get_contact_enrollment(
    contactId: str,
) -> dict:
    """Get the enrollment status of a contact in sequences.

    Args:
        contactId: The contact ID to check enrollment for
    """
    client = get_client()
    try:
        return await client.get(
            f"{_SEQ_BASE}/enrollments/contact/{contactId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Workflows (Automation V4 — Developer Preview)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_workflows_list(
    limit: int | None = None,
    after: str | None = None,
) -> dict:
    """⚠️ DEVELOPER PREVIEW — may change. List automation workflows.

    Args:
        limit: Maximum number of workflows to return
        after: Pagination cursor from previous response
    """
    client = get_client()
    params: dict = {}
    if limit is not None:
        params["limit"] = limit
    if after is not None:
        params["after"] = after
    try:
        return await client.get(_FLOW_BASE, params=params or None)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflows_get(flowId: str) -> dict:
    """⚠️ DEVELOPER PREVIEW. Get a single automation workflow by ID.

    Args:
        flowId: The workflow (flow) ID to retrieve
    """
    client = get_client()
    try:
        return await client.get(f"{_FLOW_BASE}/{flowId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflows_create(
    type: str,
    name: str,
    actions: list[dict] | None = None,
    enrollmentCriteria: dict | None = None,
) -> dict:
    """⚠️ DEVELOPER PREVIEW. Create an automation workflow.

    Args:
        type: Workflow type
        name: Display name for the workflow
        actions: List of action definitions for the workflow
        enrollmentCriteria: Criteria that trigger enrollment into the workflow
    """
    client = get_client()
    body: dict = {"type": type, "name": name}
    if actions is not None:
        body["actions"] = actions
    if enrollmentCriteria is not None:
        body["enrollmentCriteria"] = enrollmentCriteria
    try:
        return await client.post(_FLOW_BASE, json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflows_update(
    flowId: str,
    type: str | None = None,
    name: str | None = None,
    actions: list[dict] | None = None,
    enrollmentCriteria: dict | None = None,
) -> dict:
    """⚠️ DEVELOPER PREVIEW. Update an automation workflow.

    Args:
        flowId: The workflow (flow) ID to update
        type: Workflow type
        name: Display name for the workflow
        actions: List of action definitions for the workflow
        enrollmentCriteria: Criteria that trigger enrollment into the workflow
    """
    client = get_client()
    body: dict = {}
    if type is not None:
        body["type"] = type
    if name is not None:
        body["name"] = name
    if actions is not None:
        body["actions"] = actions
    if enrollmentCriteria is not None:
        body["enrollmentCriteria"] = enrollmentCriteria
    try:
        return await client.put(f"{_FLOW_BASE}/{flowId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflows_delete(flowId: str) -> dict:
    """⚠️ DEVELOPER PREVIEW. Delete an automation workflow.

    Args:
        flowId: The workflow (flow) ID to delete
    """
    client = get_client()
    try:
        await client.delete(f"{_FLOW_BASE}/{flowId}")
        return {
            "success": True,
            "message": f"Workflow {flowId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflows_batch_read(inputs: list[dict]) -> dict:
    """⚠️ DEVELOPER PREVIEW. Batch read multiple workflows by ID.

    Args:
        inputs: List of dicts each containing an 'id' field — e.g.
            [{"id": "123"}, {"id": "456"}]
    """
    client = get_client()
    body: dict = {"inputs": inputs}
    try:
        return await client.post(f"{_FLOW_BASE}/batch/read", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Custom Workflow Actions (Actions V4)
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_workflow_actions_list(appId: str) -> dict:
    """List custom workflow action definitions for an app.

    Args:
        appId: The HubSpot app ID
    """
    client = get_client()
    try:
        return await client.get(f"{_ACTIONS_BASE}/{appId}")
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_actions_get(
    appId: str,
    definitionId: str,
) -> dict:
    """Get a single custom workflow action definition.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID
    """
    client = get_client()
    try:
        return await client.get(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_actions_create(
    appId: str,
    actionUrl: str,
    inputFields: list[dict] | None = None,
    outputFields: list[dict] | None = None,
    published: bool | None = None,
    objectTypes: list[str] | None = None,
    labels: dict | None = None,
) -> dict:
    """Create a custom workflow action. Set published=True to make visible to users.

    Actions are created in unpublished state by default.

    Args:
        appId: The HubSpot app ID
        actionUrl: The URL that HubSpot will call when the action executes
        inputFields: List of input field definitions
        outputFields: List of output field definitions
        published: Whether the action should be visible to users
        objectTypes: List of object types the action applies to
        labels: Localised label definitions for the action
    """
    client = get_client()
    body: dict = {"actionUrl": actionUrl}
    if inputFields is not None:
        body["inputFields"] = inputFields
    if outputFields is not None:
        body["outputFields"] = outputFields
    if published is not None:
        body["published"] = published
    if objectTypes is not None:
        body["objectTypes"] = objectTypes
    if labels is not None:
        body["labels"] = labels
    try:
        return await client.post(f"{_ACTIONS_BASE}/{appId}", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_actions_update(
    appId: str,
    definitionId: str,
    actionUrl: str | None = None,
    inputFields: list[dict] | None = None,
    outputFields: list[dict] | None = None,
    published: bool | None = None,
    objectTypes: list[str] | None = None,
    labels: dict | None = None,
) -> dict:
    """Update a custom workflow action definition.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID to update
        actionUrl: The URL that HubSpot will call when the action executes
        inputFields: List of input field definitions
        outputFields: List of output field definitions
        published: Whether the action should be visible to users
        objectTypes: List of object types the action applies to
        labels: Localised label definitions for the action
    """
    client = get_client()
    body: dict = {}
    if actionUrl is not None:
        body["actionUrl"] = actionUrl
    if inputFields is not None:
        body["inputFields"] = inputFields
    if outputFields is not None:
        body["outputFields"] = outputFields
    if published is not None:
        body["published"] = published
    if objectTypes is not None:
        body["objectTypes"] = objectTypes
    if labels is not None:
        body["labels"] = labels
    try:
        return await client.patch(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_actions_delete(
    appId: str,
    definitionId: str,
) -> dict:
    """Delete a custom workflow action definition.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID to delete
    """
    client = get_client()
    try:
        await client.delete(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}"
        )
        return {
            "success": True,
            "message": f"Action definition {definitionId} deleted successfully",
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Workflow Action Functions
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_workflow_action_functions_list(
    appId: str,
    definitionId: str,
) -> dict:
    """List functions for a custom workflow action definition.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID
    """
    client = get_client()
    try:
        return await client.get(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}/functions"
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_action_functions_upsert(
    appId: str,
    definitionId: str,
    functionType: str,
    functionSource: str,
) -> dict:
    """Create or update a function for a custom workflow action.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID
        functionType: PRE_ACTION_EXECUTION (transforms payload before webhook)
            or POST_FETCH_OPTIONS (populates dropdown options)
        functionSource: The function source code
    """
    client = get_client()
    body: dict = {"functionSource": functionSource}
    try:
        return await client.put(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}/functions/{functionType}",
            json=body,
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_action_functions_delete(
    appId: str,
    definitionId: str,
    functionType: str,
) -> dict:
    """Delete a function from a custom workflow action definition.

    Args:
        appId: The HubSpot app ID
        definitionId: The action definition ID
        functionType: PRE_ACTION_EXECUTION or POST_FETCH_OPTIONS
    """
    client = get_client()
    try:
        await client.delete(
            f"{_ACTIONS_BASE}/{appId}/{definitionId}/functions/{functionType}"
        )
        return {
            "success": True,
            "message": (
                f"Function {functionType} deleted from action {definitionId}"
            ),
        }
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


# ---------------------------------------------------------------------------
# Workflow Action Callbacks
# ---------------------------------------------------------------------------


@mcp.tool()
async def hubspot_workflow_action_callbacks_complete(
    callbackId: str,
    outputFields: dict | None = None,
) -> dict:
    """Complete a callback for an async custom workflow action.

    Args:
        callbackId: The callback ID to complete
        outputFields: Optional dict of output field values to return
    """
    client = get_client()
    body: dict = {}
    if outputFields is not None:
        body["outputFields"] = outputFields
    try:
        return await client.post(
            f"{_CALLBACKS_BASE}/{callbackId}/complete", json=body
        )
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}


@mcp.tool()
async def hubspot_workflow_action_callbacks_batch_complete(
    inputs: list[dict],
) -> dict:
    """Batch complete callbacks for async custom workflow actions.

    Args:
        inputs: List of dicts each containing 'callbackId' and optional
            'outputFields' — e.g. [{"callbackId": "abc", "outputFields": {...}}]
    """
    client = get_client()
    body: dict = {"inputs": inputs}
    try:
        return await client.post(f"{_CALLBACKS_BASE}/complete", json=body)
    except HubSpotError as e:
        return {"error": str(e), "status_code": e.status_code}
