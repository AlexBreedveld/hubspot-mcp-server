"""Tool modules for the HubSpot MCP Server.

Importing this package registers all tools on the mcp server instance.
Each module is loaded via importlib so that the server can start even
when some tool modules have not been created yet.
"""

import importlib
import logging

logger = logging.getLogger(__name__)

_TOOL_MODULES = [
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

for _mod_name in _TOOL_MODULES:
    try:
        importlib.import_module(f"hubspot_mcp_server.tools.{_mod_name}")
    except ImportError as e:
        logger.warning("Could not load tool module '%s': %s", _mod_name, e)
