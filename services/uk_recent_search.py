"""
UK Recent inventory search service implementation
Based on Marketcheck API /search/car/uk/recents endpoint structure
"""
import json
import logging
import httpx
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class UKRecentSearchService(BaseService):
    """Service for UK recent inventory search operations following Marketcheck API structure"""

    def __init__(self):
        super().__init__("uk_recent_search")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "UK recent inventory search for EXPIRED/SOLD listings only (last 90 days) - does NOT include active listings",
            "endpoints": ["/search/car/uk/recents"],
            "methods": ["search_recent_cars"],
            "region": "UK",
            "purpose": "Market analysis of expired/sold UK listings from last 90 days for historical trends and pricing analysis",
            "important_disclaimer": {
                "vin_vs_listing": "A single VIN can have multiple listings with unique listing IDs. Listing ID changes when price or miles change.",
                "expired_behavior": "'expired' is a VIN-level filter, not a listing-level filter. expired=true means the VIN is no longer in active inventory. expired=false means the VIN is still active somewhere in inventory, but the listings returned are still expired listings of that VIN (e.g. older listing IDs where price/miles changed). This endpoint ALWAYS returns expired listings regardless of the expired filter value.",
                "data_distinction": "This endpoint always returns expired/historical listing data. Use /search/car/uk/active for current active listings."
            },
            "key_differences_from_active_search": [
                "ONLY includes expired/sold listings (NO active listings)",
                "Covers last 90 days of expired inventory data",
                "Designed for historical market analysis and sold vehicle trends",
                "Use 'sold=true' to specifically filter for sold listings vs just expired",
                "Use 'expired=false' to filter for VINs still active in inventory — returned listings are still expired listings of those VINs, not active listings"
            ],
            "supported_parameters": [
                "latitude", "longitude", "radius",
                "zip", "car_include_lease", "car_include_finance", "lease_term",
                "lease_down_payment", "lease_emp", "finance_loan_term", "finance_loan_apr",
                "finance_emp", "finance_down_payment", "finance_down_payment_per",
                "car_car_type", "carfax_1_owner", "carfax_clean_title", "year_range",
                "year", "make", "model", "trim", "dealer_id", "source", "body_type",
                "body_subtype", "vehicle_type", "wheelbase_category", "ymmt", "match",
                "cylinders", "transmission", "doors", "drivetrain", "exterior_color",
                "interior_color", "base_exterior_color", "base_interior_color",
                "base_ext_color", "base_int_color", "engine", "engine_size", "engine_aspiration"
            ]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        try:
            self.inject_api_key(params)
            headers = self.get_request_headers()
            logger.debug(f"Final API parameters for UK recent search: {params}")

            full_url = f"{self.api_base_url}/{endpoint}"
            logger.debug(f"Making UK recent search API call to: {full_url}")
            logger.debug(f"With parameters: {params}")

            response = await self.client.get(
                full_url,
                headers=headers,
                params=params
            )

            logger.debug(f"UK recent search API response status code: {response.status_code}")
            logger.debug(f"UK recent search API response URL: {response.url}")

            if not response.is_success:
                try:
                    error_body = response.json()
                except Exception:
                    error_body = {"error": response.text[:500]}
                logger.error(f"HTTP error {response.status_code}: {error_body}")
                return {"success": False, "status_code": response.status_code, **error_body}

            api_data = response.json()

            response_str = json.dumps(api_data, default=str)
            logger.info(f"Raw UK recent search API response: {response_str[:1000]}...")

            listings = api_data.get("listings", [])
            facets = api_data.get("facets", {})
            stats = api_data.get("stats", {})
            range_facets = api_data.get("range_facets", {})

            logger.info(f"Extracted {len(listings)} UK recent listings from API response")

            response_data = {
                "num_found": api_data.get("num_found", len(listings)),
                "start": params.get("start", 0),
                "rows": params.get("rows", len(listings)),
                "listings": listings,
                "region": "UK",
                "facets": facets,
                "stats": stats,
                "range_facets": range_facets,
            }

            return {
                "success": True,
                "service": "uk_recent_search",
                "data": response_data
            }

        except httpx.RequestError as e:
            logger.error(f"Request exception: {str(e)}")
            return {
                "success": False,
                "service": "uk_recent_search",
                "error": f"Request failed: {str(e)}"
            }
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {str(e)}")
            return {
                "success": False,
                "service": "uk_recent_search",
                "error": f"Invalid JSON response: {str(e)}"
            }
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return {
                "success": False,
                "service": "uk_recent_search",
                "error": f"Unexpected error: {str(e)}"
            }

    async def search_recent_cars(self, **filters) -> str:
        """
        Search for recent/expired UK cars with comprehensive filtering
        """
        logger.info(f"UK Recent search request with filters: {filters}")

        api_params = {k: v for k, v in filters.items() if v is not None and v != ""}

        result = await self.direct_api_call("search/car/uk/recents", **api_params)

        return json.dumps(result, default=str)
