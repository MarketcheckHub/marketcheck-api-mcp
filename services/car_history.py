"""
Car history service implementation
Based on Marketcheck API /history/car/{vin} endpoint structure
"""
import json
import logging

from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class CarHistoryService(BaseService):
    """Service for car history operations following Marketcheck API structure"""

    def __init__(self):
        super().__init__("car_history")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "Car history operations following Marketcheck API structure",
            "endpoints": [
                "/history/car/{vin}"
            ],
            "methods": [
                "get_car_history"
            ]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        """
        Make a direct API call to the Marketcheck API
        """
        self.inject_api_key(params)

        full_url = f"{self.api_base_url}/{endpoint}"

        response = await self.client.get(full_url, params=params)

        response.raise_for_status()

        return response.json()

    async def get_car_history(self, **params) -> str:
        """
        Get a car's online listing history by VIN
        """
        try:
            if 'vin' not in params:
                raise ValueError("VIN is required for car history lookup")

            vin = params.get('vin')
            if not vin or len(vin) != 17:
                raise ValueError("VIN must be exactly 17 characters")

            endpoint = f"history/car/{vin}"

            response = await self.direct_api_call(endpoint, **params)

            if "error" in response:
                return json.dumps(response, indent=2)

            return json.dumps(response, indent=2)

        except Exception as e:
            error_response = {
                "error": f"Car history lookup failed: {str(e)}",
                "endpoint": f"/history/car/{params.get('vin', 'UNKNOWN')}",
                "service": self.name
            }
            return json.dumps(error_response, indent=2)
