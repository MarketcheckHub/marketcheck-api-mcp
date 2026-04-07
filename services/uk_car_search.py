"""
UK Car search service implementation
Based on Marketcheck API /search/car/uk/active endpoint structure
"""
import json
import logging
import httpx
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class UKCarSearchService(BaseService):
    """Service for UK car search operations"""

    def __init__(self):
        super().__init__("uk_car_search")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "UK car search operations for active cars in the UK market",
            "endpoints": ["/search/car/uk/active"],
            "methods": ["search_active_cars"],
            "region": "UK",
            "supported_parameters": [
                "latitude", "longitude", "radius",
                "postal_code", "zip", "car_type", "year", "year_range",
                "make", "model", "variant", "trim", "body_type", "ymmt",
                "transmission", "doors", "drivetrain", "exterior_color",
                "interior_color", "engine", "miles_range", "price_range",
                "msrp_range", "sort_by", "sort_order", "rows", "start",
                "msa_code", "facets", "range_facets", "facet_sort", "stats",
                "country", "car_plot", "car_nodedup", "car_dedup",
                "county", "state"
            ]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        """
        Make a direct API call to the Marketcheck UK API
        """
        url = f"{self.api_base_url}/{endpoint}"
        self.inject_api_key(params)
        logger.debug(f"Making UK API call to {url} with params: {params}")
        try:
            response = await self.client.get(url, params=params, headers=self.get_request_headers())
            logger.debug(f"UK API response status code: {response.status_code}")

            if response.status_code == 200:
                api_data = response.json()

                listings = api_data.get("listings", [])
                facets = api_data.get("facets", {})
                stats = api_data.get("stats", {})
                logger.info(f"Extracted {len(listings)} UK listings from API response")

                response_data = {
                    "num_found": api_data.get("num_found", len(listings)),
                    "start": params.get("start", 0),
                    "rows": params.get("rows", len(listings)),
                    "listings": listings,
                    "region": "UK",
                    "facets": facets,
                    "stats": stats
                }

                return {
                    "success": True,
                    "service": "uk_car_search",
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
        Search for active cars in UK using real API call to Marketcheck
        """
        logger.info(f"UK Car search request with filters: {filters}")

        api_params = {k: v for k, v in filters.items() if v is not None and v != ""}

        result = await self.direct_api_call("search/car/uk/active", **api_params)

        return json.dumps(result, default=str)
