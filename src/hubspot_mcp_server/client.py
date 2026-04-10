"""HubSpot API client with async HTTP support."""

import os
from typing import Any

import httpx


class HubSpotError(Exception):
    """Base exception for HubSpot API errors."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        response_body: str | None = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.response_body = response_body


class HubSpotRateLimitError(HubSpotError):
    """Raised when the HubSpot API returns a 429 rate limit response."""

    pass


class HubSpotClient:
    """Async HTTP client for the HubSpot API.

    Reads the ``HUBSPOT_APP_TOKEN`` environment variable at initialization and
    uses it as a Bearer token for all requests.
    """

    BASE_URL = "https://api.hubapi.com"

    def __init__(self) -> None:
        token = os.environ.get("HUBSPOT_APP_TOKEN")
        if not token:
            raise ValueError(
                "HUBSPOT_APP_TOKEN environment variable is required. "
                "Set it to your HubSpot Private App token."
            )
        self._client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            timeout=30.0,
        )

    async def _request(
        self, method: str, path: str, **kwargs: Any
    ) -> dict | list | None:
        """Send an HTTP request and return the parsed JSON response."""
        response = await self._client.request(method, path, **kwargs)

        if response.status_code == 429:
            raise HubSpotRateLimitError(
                "HubSpot API rate limit exceeded. Please retry after a moment.",
                status_code=429,
                response_body=response.text,
            )

        if response.status_code >= 400:
            raise HubSpotError(
                f"HubSpot API error {response.status_code}: {response.text[:500]}",
                status_code=response.status_code,
                response_body=response.text,
            )

        if response.status_code == 204 or not response.content:
            return None

        return response.json()

    async def get(
        self, path: str, params: dict | None = None
    ) -> dict | list | None:
        """Send a GET request."""
        return await self._request("GET", path, params=params)

    async def post(
        self,
        path: str,
        json: dict | None = None,
        params: dict | None = None,
    ) -> dict | list | None:
        """Send a POST request."""
        return await self._request("POST", path, json=json, params=params)

    async def patch(
        self, path: str, json: dict | None = None
    ) -> dict | list | None:
        """Send a PATCH request."""
        return await self._request("PATCH", path, json=json)

    async def delete(
        self, path: str, params: dict | None = None
    ) -> dict | list | None:
        """Send a DELETE request."""
        return await self._request("DELETE", path, params=params)

    async def put(
        self,
        path: str,
        json: dict | None = None,
        params: dict | None = None,
    ) -> dict | list | None:
        """Send a PUT request."""
        return await self._request("PUT", path, json=json, params=params)

    async def close(self) -> None:
        """Close the underlying HTTP client."""
        await self._client.aclose()


# ---------------------------------------------------------------------------
# Module-level singleton
# ---------------------------------------------------------------------------

_client: HubSpotClient | None = None


def get_client() -> HubSpotClient:
    """Return a lazily-initialized singleton :class:`HubSpotClient`."""
    global _client
    if _client is None:
        _client = HubSpotClient()
    return _client
