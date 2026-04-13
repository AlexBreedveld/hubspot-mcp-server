"""Tool modules for the HubSpot MCP Server.

Importing this package registers all tools on the mcp server instance.

Set HUBSPOT_TOOL_MODE environment variable to control which tools are loaded:
  - "consolidated" (default): 10 proxy tools — low token usage, ideal for Open WebUI
  - "legacy": ~679 individual tools — full granularity, for clients that can handle it
"""

import importlib
import logging
import os

logger = logging.getLogger(__name__)

_TOOL_MODE = os.environ.get("HUBSPOT_TOOL_MODE", "consolidated").lower()

# Consolidated mode: 10 proxy tools (low token usage, Streamable HTTP / Open WebUI)
_CONSOLIDATED_MODULES = [
    "crm",
    "crm_engagements_proxy",
    "crm_associations_proxy",
    "crm_properties_proxy",
    "crm_pipelines_proxy",
    "crm_other_proxy",
    "content",
    "automation_proxy",
    "conversations_proxy",
    "settings_proxy",
]

# Legacy mode: original ~679 individual tools
_LEGACY_MODULES = [
    "crm_objects",
    "crm_engagements",
    "crm_properties",
    "crm_associations",
    "crm_pipelines",
    "crm_lists",
    "crm_imports_exports",
    "crm_owners",
    "crm_extensions",
    "crm_other",
    "cms",
    "marketing",
    "automation",
    "conversations",
    "events",
    "files",
    "settings",
    "webhooks",
]

_TOOL_MODULES = _CONSOLIDATED_MODULES if _TOOL_MODE != "legacy" else _LEGACY_MODULES

logger.debug("HubSpot MCP Server starting in '%s' mode (%d modules)", _TOOL_MODE, len(_TOOL_MODULES))

for _mod_name in _TOOL_MODULES:
    try:
        importlib.import_module(f"hubspot_mcp_server.tools.{_mod_name}")
    except ImportError as e:
        logger.warning("Could not load tool module '%s': %s", _mod_name, e)
