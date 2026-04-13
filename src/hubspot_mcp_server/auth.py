"""Bearer token authentication for the HubSpot MCP Server.

When ``HUBSPOT_MCP_TOKEN`` is set, the Streamable HTTP transport will require
every request to include an ``Authorization: Bearer <token>`` header whose
value matches the configured token.

This follows the MCP specification's bearer-token authentication model and
works out-of-the-box with Open WebUI's "Bearer" auth mode.
"""

from __future__ import annotations

import logging
import os
from typing import Any

from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings

logger = logging.getLogger(__name__)

_MCP_TOKEN_ENV = "HUBSPOT_MCP_TOKEN"


class StaticBearerTokenVerifier(TokenVerifier):
    """Validates incoming bearer tokens against a pre-shared static secret.

    This is the simplest possible ``TokenVerifier`` — suitable for
    single-tenant deployments where both the server operator and the MCP
    client share a secret out-of-band (e.g. via an environment variable
    or a config file entry in Open WebUI).
    """

    def __init__(self, expected_token: str) -> None:
        self._expected = expected_token

    async def verify_token(self, token: str) -> AccessToken | None:
        if token != self._expected:
            return None
        return AccessToken(
            token=token,
            client_id="static",
            scopes=[],
        )


def build_auth_params() -> dict[str, Any]:
    """Return the ``auth`` + ``token_verifier`` kwargs for :class:`FastMCP`.

    If ``HUBSPOT_MCP_TOKEN`` is not set, returns an empty dict (auth
    disabled).  Otherwise returns the two keyword arguments that
    ``FastMCP.__init__`` needs to enable bearer-token auth on the
    Streamable HTTP transport.
    """
    token = os.environ.get(_MCP_TOKEN_ENV)
    if not token:
        logger.debug(
            "%s not set — Streamable HTTP transport will accept "
            "unauthenticated requests",
            _MCP_TOKEN_ENV,
        )
        return {}

    logger.info("Bearer-token authentication enabled via %s", _MCP_TOKEN_ENV)

    # AuthSettings requires issuer_url and resource_server_url.
    # For a static-token flow there is no real OAuth issuer; we use a
    # placeholder value.  The URL is never contacted — it only appears in
    # the ``WWW-Authenticate`` response header on 401 errors so that
    # compliant clients know where to discover authorization metadata.
    host = os.environ.get("HUBSPOT_MCP_HOST", "0.0.0.0")
    port = os.environ.get("HUBSPOT_MCP_PORT", "8000")
    server_url = os.environ.get(
        "HUBSPOT_MCP_SERVER_URL",
        f"http://{host}:{port}",
    )

    return {
        "token_verifier": StaticBearerTokenVerifier(token),
        "auth": AuthSettings(
            issuer_url=server_url,
            resource_server_url=server_url,
            required_scopes=[],
        ),
    }
