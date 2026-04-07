"""
Base service class for all API services.

Uses httpx.AsyncClient for non-blocking HTTP requests, replacing the
synchronous `requests` library. A single shared client instance is used
across all services for connection pooling and proper resource management.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import os
import logging
import httpx

logger = logging.getLogger(__name__)

MARKETCHECK_API_BASE = os.getenv("MARKETCHECK_API_BASE", "https://api.marketcheck.com/v2")
MARKETCHECK_API_KEY = os.getenv("MARKETCHECK_API_KEY", "")

# Shared async HTTP client — created lazily, reused across all services.
# Connection pooling, keep-alive, and timeout are configured once here.
_shared_client: Optional[httpx.AsyncClient] = None


def get_shared_client() -> httpx.AsyncClient:
    """Get or create the shared async HTTP client."""
    global _shared_client
    if _shared_client is None or _shared_client.is_closed:
        _shared_client = httpx.AsyncClient(
            timeout=httpx.Timeout(60.0, connect=10.0),
            limits=httpx.Limits(max_connections=50, max_keepalive_connections=10),
            follow_redirects=True,
        )
    return _shared_client


async def close_shared_client():
    """Close the shared client (call on server shutdown)."""
    global _shared_client
    if _shared_client is not None and not _shared_client.is_closed:
        await _shared_client.aclose()
        _shared_client = None


class BaseService(ABC):
    """Base class for all API services"""

    def __init__(self, name: str):
        self.name = name
        self.api_base_url = MARKETCHECK_API_BASE

    @property
    def client(self) -> httpx.AsyncClient:
        """Access the shared async HTTP client."""
        return get_shared_client()

    def get_request_headers(self) -> Dict[str, str]:
        return {"User-Agent": "MCP-Server/1.0", "Accept": "application/json"}

    def inject_api_key(self, params: Dict[str, Any]) -> None:
        """Inject the API key from the environment variable into params."""
        if not MARKETCHECK_API_KEY:
            raise ValueError("MARKETCHECK_API_KEY environment variable is not set")
        params["api_key"] = MARKETCHECK_API_KEY

    @abstractmethod
    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        pass

    @abstractmethod
    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        """Make a direct API call to the service's API"""
        pass

    def format_response(self, success: bool, data: Any = None, error: Optional[str] = None) -> str:
        """Format standard JSON response"""
        import json
        response = {
            "success": success,
            "service": self.name
        }

        if success and data is not None:
            response["data"] = data
        elif not success and error:
            response["error"] = error

        return json.dumps(response, indent=2, default=str)
