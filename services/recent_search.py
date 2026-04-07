"""
Recent inventory search service implementation
Based on Marketcheck API /search/car/recents endpoint structure
"""
import json
import logging
import httpx
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class RecentSearchService(BaseService):
    """Service for recent inventory search operations following Marketcheck API structure"""

    def __init__(self):
        super().__init__("recent_search")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "Recent inventory search for EXPIRED/SOLD listings only (last 90 days) - does NOT include active listings",
            "endpoints": ["/search/car/recents"],
            "methods": ["search_recent_cars"],
            "purpose": "Market analysis of expired/sold listings from last 90 days for historical trends and pricing analysis",
            "important_disclaimer": {
                "vin_vs_listing": "A single VIN can have multiple listings with unique listing IDs. Listing ID changes when price or miles change.",
                "expired_behavior": "'expired' is a VIN-level filter, not a listing-level filter. expired=true means the VIN is no longer in active inventory. expired=false means the VIN is still active somewhere in inventory, but the listings returned are still expired listings of that VIN (e.g. older listing IDs where price/miles changed). This endpoint ALWAYS returns expired listings regardless of the expired filter value.",
                "data_distinction": "This endpoint always returns expired/historical listing data. Use /search/car/active for current active listings."
            },
            "key_differences_from_active_search": [
                "ONLY includes expired/sold listings (NO active listings)",
                "Covers last 90 days of expired inventory data",
                "Designed for historical market analysis and sold vehicle trends",
                "Use 'sold=true' to specifically filter for sold listings vs just expired",
                "Use 'expired=false' to filter for VINs still active in inventory — returned listings are still expired listings of those VINs, not active listings"
            ],
            "restrictions": [
                "Requires one of: city, state, zip, (latitude+longitude+radius), source, or dealer_id",
                "Radius cannot be greater than 100 for geo spatial queries",
                "Does not accept facets, stats and range_facets in a single call",
                "Charged at higher rates than active search endpoint"
            ]
        }

    async def direct_api_call(self, endpoint: str, headers, **params) -> Dict[str, Any]:
        try:
            self.inject_api_key(params)
            headers.update(self.get_request_headers())
            logger.warning("Direct API call to Marketcheck recent search endpoint headers: %s", headers)
            logger.debug(f"Final API parameters for recent search: {params}")

            full_url = f"{self.api_base_url}/{endpoint}"
            logger.debug(f"Making recent search API call to: {full_url}")
            logger.debug(f"With parameters: {params}")

            response = await self.client.get(
                full_url,
                headers=headers,
                params=params
            )

            logger.debug(f"Recent search API response status code: {response.status_code}")
            logger.debug(f"Recent search API response URL: {response.url}")

            if not response.is_success:
                try:
                    error_body = response.json()
                except Exception:
                    error_body = {"error": response.text[:500]}
                logger.error(f"HTTP error {response.status_code}: {error_body}")
                return {"success": False, "status_code": response.status_code, **error_body}

            api_data = response.json()

            response_str = json.dumps(api_data, default=str)
            logger.info(f"Raw recent search API response: {response_str[:1000]}...")

            listings = api_data.get("listings", [])
            facets = api_data.get("facets", {})
            stats = api_data.get("stats", {})
            range_facets = api_data.get("range_facets", {})

            logger.info(f"Extracted {len(listings)} recent listings from API response")

            response_data = {
                "num_found": api_data.get("num_found", len(listings)),
                "start": params.get("start", 0),
                "rows": params.get("rows", len(listings)),
                "listings": listings,
                "facets": facets,
                "stats": stats,
                "range_facets": range_facets
            }

            return {
                "success": True,
                "service": "recent_search",
                "data": response_data
            }

        except httpx.RequestError as e:
            error_msg = f"Request failed: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "service": "recent_search",
                "error": error_msg
            }
        except json.JSONDecodeError as e:
            error_msg = f"Failed to parse JSON response: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "service": "recent_search",
                "error": error_msg
            }
        except Exception as e:
            error_msg = f"Unexpected error in direct_api_call: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "service": "recent_search",
                "error": error_msg
            }

    async def search_recent_cars(self, **filters) -> str:
        """
        Search for past inventory cars (last 90 days inventory)
        """
        try:
            logger.debug(f"RecentSearchService.search_recent_cars called with filters: {filters}")

            required_filters = ['city', 'state', 'zip', 'source', 'dealer_id']
            geo_filters = ['latitude', 'longitude', 'radius']

            has_required = any(filters.get(f) for f in required_filters)
            has_geo = all(filters.get(f) for f in geo_filters)

            if not has_required and not has_geo:
                error_msg = "Recent inventory search requires one of: city, state, zip, (latitude+longitude+radius), source, or dealer_id"
                logger.error(error_msg)
                return self.format_response(False, error=error_msg)

            if has_geo and filters.get('radius', 0) > 100:
                error_msg = "Radius cannot be greater than 100 for geo spatial queries in recent inventory search"
                logger.error(error_msg)
                return self.format_response(False, error=error_msg)

            api_params = {}
            for key, value in filters.items():
                if value is not None:
                    api_params[key] = value

            logger.info(f"Processed API parameters: {api_params}")
            endpoint = "search/car/recents"
            api_response = await self.direct_api_call(endpoint, {}, **api_params)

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
