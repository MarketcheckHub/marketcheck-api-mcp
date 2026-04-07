"""
NeoVIN decoder service implementation
Based on Marketcheck API /decode/car/neovin/{vin}/specs endpoint structure
"""
import json
import logging
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class NeoVINDecoderService(BaseService):
    """Service for NeoVIN decoder operations following Marketcheck API structure"""

    def __init__(self):
        super().__init__("neovin_decoder")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "NeoVIN decoder operations following Marketcheck API structure",
            "endpoints": [
                "/decode/car/neovin/{vin}/specs"
            ],
            "methods": [
                "decode_vin_neovin"
            ]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        vin = params.pop("vin", None)
        if not vin:
            return {"error": "VIN is required for NeoVIN decode"}
        self.inject_api_key(params)

        response = await self.client.get(
            f"{self.api_base_url}/{endpoint}",
            headers=self.get_request_headers(),
            params=params
        )
        response.raise_for_status()
        api_data = response.json()

        return {
            "success": True,
            "service": "neovin_decoder",
            "data": api_data
        }

    async def decode_vin_neovin(self, **params) -> str:
        """
        Get vehicle specifications from NeoVIN decoder by VIN
        """
        try:
            vin = params.get("vin", "").strip()
            if not vin or len(vin) != 17:
                return json.dumps({
                    "error": "Invalid VIN",
                    "message": "VIN must be exactly 17 characters long",
                    "vin_provided": vin
                })

            endpoint = f"decode/car/neovin/{vin}/specs"

            query_params = {}

            if "include_generic" in params and params["include_generic"] is not None:
                query_params["include_generic"] = str(params["include_generic"]).lower()

            if "include_avl_opts" in params and params["include_avl_opts"] is not None:
                query_params["include_avl_opts"] = str(params["include_avl_opts"]).lower()

            api_params = {"vin": vin}
            api_params.update(query_params)

            response_data = await self.direct_api_call(
                endpoint,
                **api_params
            )
            keys_to_exclude = []
            if isinstance(response_data, dict):
                filtered_response = {k: v for k, v in response_data.items() if k not in keys_to_exclude}
            else:
                filtered_response = response_data

            return json.dumps(filtered_response, indent=2, default=str)

        except Exception as e:
            error_response = {
                "error": "NeoVIN decoder request failed",
                "message": str(e),
                "endpoint": endpoint if 'endpoint' in locals() else "unknown",
                "parameters": params
            }
            return json.dumps(error_response, indent=2)
