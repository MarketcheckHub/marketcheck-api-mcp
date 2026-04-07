"""
MCP Tools for price prediction operations
"""
from typing import Optional
from fastmcp import FastMCP
from services.price_prediction import PricePredictionService
from services import get_service_registry
from utils.types import LLMInt, LLMBool
from utils import convert_int_to_string, convert_bool_to_string


def register_price_prediction_tools(mcp: FastMCP):
    """Register price prediction tools with the MCP server"""
    
    price_service = get_service_registry().get_service("price_prediction")
    assert isinstance(price_service, PricePredictionService)
    
    @mcp.tool()
    async def predict_price_with_comparables(
        # VIN (required for comparable analysis)
        vin: str,
        
        # Vehicle details (miles optional with default)
        miles: LLMInt = 50000,
        
        # Dealer information (optional with default)
        dealer_type: str = "franchise",
        
        # Location (optional with default)
        zip: Optional[str] = "50501",
        city: Optional[str] = None,
        state: Optional[str] = None,
        
        # Additional options
        is_certified: LLMBool = False
    ) -> str:
        """
        Predict car price along with comparable vehicles in the market.
        
        This provides predicted price, MSRP along with active set comparables to help
        understand market positioning and competitive pricing.
        
        Args:
            vin: Vehicle Identification Number (17 characters, required)
            miles: Miles the vehicle has driven in total (default: 50,000)
            dealer_type: Filter based on dealer type (independent or franchise, default: 'franchise')
            zip: Location ZIP code (default: '50501' - Des Moines, IA)
            city: City of the car (optional if zip provided)
            state: State of the car (optional if zip provided)
            is_certified: Boolean to indicate if car is certified or not (default: False)
            
        Returns:
            JSON string with predicted price and comparable vehicles data
        """
        
        # Validate dealer_type
        if dealer_type not in ['independent', 'franchise']:
            raise ValueError("dealer_type must be either 'independent' or 'franchise'")
        
        # Build filters dictionary
        filters = {
            'vin': vin,
            'miles': convert_int_to_string(miles),
            'dealer_type': dealer_type,
            'is_certified': convert_bool_to_string(is_certified)
        }
        
        # Add location parameters - prefer city/state over zip if both provided
        if city and state:
            filters['city'] = city
            filters['state'] = state
        elif zip:
            filters['zip'] = zip
        
        return await price_service.predict_price_with_comparables(**filters)