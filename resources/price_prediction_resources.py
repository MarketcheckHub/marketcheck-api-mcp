"""
MCP Resources for price prediction operations
"""
from fastmcp import FastMCP
from services.price_prediction import PricePredictionService
from services import get_service_registry


def register_price_prediction_resources(mcp: FastMCP):
    """Register price prediction resources with the MCP server"""
    
    price_service = get_service_registry().get_service("price_prediction")
    assert isinstance(price_service, PricePredictionService)
    
    @mcp.resource("price://predict/info")
    def get_price_prediction_info() -> str:
        """Get information about price prediction capabilities"""
        info = {
            "service": "Price Prediction",
            "description": "Car price prediction service",
            "capabilities": [
                "VIN-based price prediction",
                "Price prediction with comparable vehicles"
            ],
            "endpoints": [
                "/predict/car/us/marketcheck_price/comparables"
            ],
            "required_parameters": {
                "vin": "17-character Vehicle Identification Number",
                "miles": "Vehicle mileage (required for used cars)",
                "dealer_type": "Dealer type (independent or franchise)",
                "location": "Either 'zip' OR both 'city' and 'state'"
            },
            "optional_parameters": {
                "zip": "Location ZIP code (required if city/state not provided)",
                "city": "City location (required if zip not provided)",
                "state": "State location (required if zip not provided)",
                "is_certified": "Whether vehicle is certified"
            },
            "example_usage": {                
                "with_city_state": {
                    "tool": "predict_price_with_comparables",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186",
                        "miles": 50000,
                        "dealer_type": "franchise",
                        "city": "Beverly Hills",
                        "state": "CA",
                        "is_certified": "true"
                    }
                },
                "with_zip": {
                    "tool": "predict_price_with_comparables",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186",
                        "miles": 50000,
                        "dealer_type": "independent",
                        "zip": "90210",
                        "is_certified": "false"
                    }
                }
            }
        }
        
        import json
        return json.dumps(info, indent=2)
    
    @mcp.resource("price://predict/vin/{vin}")
    def get_vin_prediction_template(vin: str) -> str:
        """Get a template for price prediction based on a VIN"""
        template = {
            "vin": vin,
            "description": f"Price prediction template for VIN: {vin}",
            "available_tools": [
                "predict_price_with_comparables"
            ],
            "suggested_parameters": {
                "vin": vin,
                "miles": "Enter vehicle mileage",
                "zip": "Enter ZIP code for location-based pricing",
                "city": "Enter city (optional)",
                "state": "Enter state (optional)",
                "dealer_type": "independent or franchise (optional)",
                "is_certified": "true/false (optional)"
            },
            "note": "Fill in the parameters to get price prediction"
        }
        
        import json
        return json.dumps(template, indent=2)
    
    @mcp.resource("price://predict/examples")
    def get_prediction_examples() -> str:
        """Get examples of how to use price prediction tools"""
        examples = {
            "title": "Price Prediction Examples",
            "description": "Examples of using MarketCheck price prediction tools",
            "examples": [
                {
                    "name": "Price with Market Comparables",
                    "description": "Get price prediction with similar vehicles in the market",
                    "tool": "predict_price_with_comparables",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186",
                        "miles": 45000,
                        "dealer_type": "franchise",
                        "zip": "90210",
                        "city": "Beverly Hills",
                        "state": "CA"
                    },
                    "expected_output": "Predicted price plus list of comparable vehicles currently for sale"
                }
            ],
            "tips": [
                "Always provide a valid 17-character VIN (required)",
                "Include mileage for used cars (required)",
                "Specify dealer_type as 'independent' or 'franchise' (required)",
                "Provide location: either ZIP code OR both city and state (required)",
                "Set is_certified for certified pre-owned vehicles (optional)"
            ]
        }
        
        import json
        return json.dumps(examples, indent=2)
