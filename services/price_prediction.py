"""
Price prediction service implementation
Based on Marketcheck API /predict/car/us/marketcheck_price endpoint structure
"""
import json
import logging
import httpx
from typing import Dict, Any
from services.base import BaseService

logger = logging.getLogger(__name__)


class PricePredictionService(BaseService):
    """Service for car price prediction operations following Marketcheck API structure"""

    def __init__(self):
        super().__init__("price_prediction")

    def get_service_info(self) -> Dict[str, Any]:
        """Return service information"""
        return {
            "service": self.name,
            "description": "Car price prediction operations with comparables",
            "endpoints": [
                "/predict/car/us/marketcheck_price/comparables"
            ],
            "methods": [
                "predict_price_with_comparables"
            ]
        }

    async def direct_api_call(self, endpoint: str, **params) -> Dict[str, Any]:
        """
        Make a direct API call to the Marketcheck API
        """
        try:
            self.inject_api_key(params)

            full_url = f"{self.api_base_url}/{endpoint}"

            response = await self.client.get(full_url, params=params)

            if not response.is_success:
                try:
                    error_body = response.json()
                except Exception:
                    error_body = {"error": response.text[:500]}
                logger.error(f"HTTP error {response.status_code}: {error_body}")
                return {"success": False, "status_code": response.status_code, **error_body}

            return response.json()

        except httpx.RequestError as e:
            return {
                "error": f"Request failed: {str(e)}",
                "service": "price_prediction"
            }
        except json.JSONDecodeError as e:
            return {
                "error": f"Failed to parse JSON response: {str(e)}",
                "service": "price_prediction"
            }
        except Exception as e:
            return {
                "error": f"Unexpected error in direct_api_call: {str(e)}",
                "service": "price_prediction"
            }

    async def predict_price_with_comparables(self, **params) -> str:
        """
        Predict car price with comparable vehicles

        Returns predicted price, MSRP along with active set comparables
        """
        try:
            if 'vin' not in params:
                raise ValueError("VIN is required for price prediction")

            if 'miles' not in params:
                params['miles'] = 50000

            if 'dealer_type' not in params:
                params['dealer_type'] = 'franchise'

            if not params.get('zip') and not (params.get('city') and params.get('state')):
                params['zip'] = '50501'

            if 'is_certified' not in params:
                params['is_certified'] = "false"

            endpoint = "predict/car/us/marketcheck_price/comparables"
            response = await self.direct_api_call(endpoint, **params)

            if "error" in response:
                return json.dumps(response, indent=2)

            return json.dumps(response, indent=2)

        except Exception as e:
            error_response = {
                "error": f"Price prediction with comparables failed: {str(e)}",
                "endpoint": "/predict/car/us/marketcheck_price/comparables",
                "service": self.name
            }
            return json.dumps(error_response, indent=2)
