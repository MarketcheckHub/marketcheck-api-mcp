"""
MCP Resources for car history operations
"""
from fastmcp import FastMCP
from services.car_history import CarHistoryService
from services import get_service_registry


def register_car_history_resources(mcp: FastMCP):
    """Register car history resources with the MCP server"""
    
    history_service = get_service_registry().get_service("car_history")
    assert isinstance(history_service, CarHistoryService)
    
    @mcp.resource("history://car/info")
    def get_car_history_info() -> str:
        """Get information about car history capabilities"""
        info = {
            "service": "Car History",
            "description": "MarketCheck car listing history service",
            "capabilities": [
                "Online listing history by VIN",
                "Historical price tracking",
                "Dealer and marketplace history",
                "Listing date and last seen information"
            ],
            "endpoints": [
                "/history/car/{vin}"
            ],
            "required_parameters": {
                "vin": "17-character Vehicle Identification Number"
            },
            "optional_parameters": {
                "fields": "Comma-separated list of fields to fetch",
                "page": "Page number for pagination (default: 1)",
                "sort_order": "Sort order - asc or desc (default: asc)"
            },
            "example_usage": {
                "basic_history": {
                    "tool": "get_car_history",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186"
                    }
                },
                "detailed_history": {
                    "tool": "get_car_history",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186",
                        "page": 1,
                        "sort_order": "desc"
                    }
                }
            },
            "response_format": {
                "type": "array",
                "description": "Array of historical listing objects",
                "items": {
                    "type": "HistoricalListing",
                    "fields": [
                        "listing_id",
                        "vin", 
                        "price",
                        "miles",
                        "listing_date",
                        "last_seen_date",
                        "dealer_name",
                        "dealer_type",
                        "city",
                        "state",
                        "listing_status"
                    ]
                }
            }
        }
        
        import json
        return json.dumps(info, indent=2)
    
    @mcp.resource("history://car/vin/{vin}")
    def get_car_history_by_vin(vin: str) -> str:
        """Get car history for a specific VIN"""
        return history_service.get_car_history(vin=vin)
    
    @mcp.resource("history://examples")
    def get_history_examples() -> str:
        """Get example VINs and use cases for car history"""
        examples = {
            "sample_vins": [
                "1HGBH41JXMN109186",
                "1FTFW1ET5DFC10312",
                "JM1BL1SF8A1234567"
            ],
            "use_cases": [
                {
                    "title": "Price History Analysis",
                    "description": "Track how a vehicle's price has changed over time across different dealers",
                    "vin": "1HGBH41JXMN109186",
                    "parameters": {
                        "sort_order": "desc"
                    }
                },
                {
                    "title": "Market Availability Tracking",
                    "description": "See when and where a vehicle was listed for sale",
                    "vin": "1FTFW1ET5DFC10312",
                    "parameters": {}
                },
                {
                    "title": "Dealer History",
                    "description": "Track which dealers have listed a specific vehicle",
                    "vin": "JM1BL1SF8A1234567",
                    "parameters": {
                        "fields": "dealer_name,dealer_type,listing_date,price"
                    }
                }
            ]
        }
        
        import json
        return json.dumps(examples, indent=2)
