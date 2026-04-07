"""
Car search service implementation
Based on Marketcheck API /search/car/active endpoint structure
"""
import json
import logging
import httpx
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class CarSearchService(BaseService):
    """Service for car search operations"""

    def __init__(self):
        super().__init__("car_search")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "Car search operations for active cars from dealers, FSBO, and auctions",
            "methods": ["search_active_cars"]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        """
        Make a direct API call to the Marketcheck API
        """
        url = f"{self.api_base_url}/{endpoint}"

        self.inject_api_key(params)

        try:
            response = await self.client.get(url, params=params, headers=self.get_request_headers())
            logger.debug(f"API response status code: {response.status_code}")

            if response.status_code == 200:
                api_data = response.json()

                listings = api_data.get("listings", [])
                facets = api_data.get("facets", {})
                stats = api_data.get("stats", {})
                logger.info(f"Extracted {len(listings)} listings from API response")

                response_data = {
                    "num_found": api_data.get("num_found", len(listings)),
                    "start": params.get("start", 0),
                    "rows": params.get("rows", len(listings)),
                    "listings": listings,
                    "seller_type": params.get("seller_type", "dealer"),
                    "facets": facets,
                    "stats": stats
                }

                return {
                    "success": True,
                    "service": "car_search",
                    "data": response_data
                }
            else:
                try:
                    error_body = response.json()
                except (ValueError, json.JSONDecodeError):
                    error_body = {"error": response.text[:500]}
                logger.error(f"HTTP error {response.status_code}: {error_body}")
                return {"success": False, "status_code": response.status_code, **error_body}

        except httpx.RequestError as e:
            logger.error(f"Network/Request error: {str(e)}")
            return {
                "success": False,
                "error": f"Network error: {str(e)}",
                "error_type": "network"
            }

    async def search_active_cars(self, **filters) -> str:
        """
        Search for active cars using real API call to Marketcheck
        """
        try:
            logger.debug(f"CarSearchService.search_active_cars called with filters: {filters}")

            api_params = {}
            for key, value in filters.items():
                if value is not None:
                    api_params[key] = value

            logger.info(f"Processed API parameters: {api_params}")

            seller_type = api_params.get("seller_type", "dealer")
            endpoint = "search/car/active"
            if seller_type == "fsbo":
                endpoint = "search/car/fsbo/active"
            elif seller_type == "auction":
                endpoint = "search/car/auction/active"
            api_response = await self.direct_api_call(endpoint, **api_params)

            logger.debug(f"API response received: {type(api_response)}")

            response_str = str(api_response)
            logger.info(f"API response: {response_str[:500]}...")

            if api_response.get("success") and "data" in api_response:
                logger.debug("API call successful, returning response")
                return json.dumps(api_response, indent=2, default=str)
            else:
                logger.error(f"API call failed: {api_response}")
                return json.dumps(api_response, indent=2, default=str)

        except Exception as e:
            return self.format_response(False, error=str(e))

    async def search_syndication_inventory(self, **filters) -> str:
        """
        Search dealer inventory using the Dealer Inventory Syndication API.
        Used when dealer_id, source, or dealership_group_* parameters are provided.
        Endpoint: GET /dealerships/inventory
        """
        try:
            logger.debug(f"CarSearchService.search_syndication_inventory called with filters: {filters}")

            api_params = {k: v for k, v in filters.items() if v is not None}

            logger.info(f"Syndication API parameters: {api_params}")

            api_response = await self.direct_api_call("dealerships/inventory", **api_params)

            logger.debug(f"Syndication API response received: {type(api_response)}")
            response_str = str(api_response)
            logger.info(f"Syndication API response: {response_str[:500]}...")

            return json.dumps(api_response, indent=2, default=str)

        except Exception as e:
            return self.format_response(False, error=str(e))
