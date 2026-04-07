"""
MCP Resources for NeoVIN decoder operations
"""
from fastmcp import FastMCP
from services.neovin_decoder import NeoVINDecoderService
from services import get_service_registry


def register_neovin_decoder_resources(mcp: FastMCP):
    """Register NeoVIN decoder resources with the MCP server"""
    
    neovin_service = get_service_registry().get_service("neovin_decoder")
    assert isinstance(neovin_service, NeoVINDecoderService)
    
    @mcp.resource("neovin://decoder/info")
    def get_neovin_decoder_info() -> str:
        """Get information about NeoVIN decoder capabilities"""
        info = {
            "service": "NeoVIN Decoder",
            "description": "Advanced VIN decoder providing comprehensive vehicle specifications",
            "capabilities": [
                "Detailed vehicle specifications by VIN",
                "Trim and version identification with confidence ratings",
                "Engine, transmission, and drivetrain details", 
                "Complete feature and option package information",
                "MSRP and pricing data including options",
                "Interior and exterior color identification",
                "Available equipment and options",
                "Dimensions, weight, and fuel economy",
                "Manufacturer codes and package descriptions"
            ],
            "endpoints": [
                "/decode/car/neovin/{vin}/specs"
            ],
            "required_parameters": {
                "vin": "17-character Vehicle Identification Number"
            },
            "optional_parameters": {
                "include_generic": "Include generic data in response (boolean, default: false)",
                "include_avl_opts": "Include available options in the response (boolean, default: false)"
            },
            "response_data": {
                "basic_info": [
                    "vin", "year", "make", "model", "trim", "version"
                ],
                "specifications": [
                    "engine", "transmission", "drivetrain", "fuel_type",
                    "doors", "body_type", "body_subtype", "seating_capacity"
                ],
                "dimensions": [
                    "length", "width", "height", "weight"
                ],
                "fuel_economy": [
                    "city_mpg", "highway_mpg"
                ],
                "pricing": [
                    "msrp", "delivery_charges", "installed_options_msrp", "combined_msrp"
                ],
                "features": [
                    "interior_color", "exterior_color", "options_packages",
                    "installed_options_details", "features", "installed_equipment"
                ],
                "confidence_ratings": [
                    "listing_confidence", "trim_confidence", "version_confidence", "transmission_confidence"
                ]
            },
            "example_usage": {
                "basic_decode": {
                    "tool": "decode_vin_neovin",
                    "parameters": {
                        "vin": "1HGBH41JXMN109186"
                    }
                },
                "detailed_decode_with_options": {
                    "tool": "decode_vin_neovin", 
                    "parameters": {
                        "vin": "1HGBH41JXMN109186",
                        "include_generic": True,
                        "include_avl_opts": True
                    }
                },
            },
            "data_quality": {
                "confidence_levels": [
                    "High - Data sourced from manufacturer specifications",
                    "Medium - Data sourced from reliable third-party sources", 
                    "Low - Data estimated or incomplete"
                ],
                "coverage": "Comprehensive coverage for vehicles from 1980 onwards",
                "accuracy": "99%+ accuracy for make, model, year identification"
            },
            "use_cases": [
                "Vehicle appraisal and valuation",
                "Insurance underwriting and claims",
                "Automotive retail and inventory management",
                "Fleet management and tracking",
                "Vehicle research and comparison",
                "Parts compatibility verification",
                "Service and maintenance planning"
            ]
        }
        
        import json
        return json.dumps(info, indent=2)
    
    @mcp.resource("neovin://decoder/examples")
    def get_neovin_decoder_examples() -> str:
        """Get example NeoVIN decoder responses and use cases"""
        examples = {
            "sample_responses": {
                "basic_response": {
                    "description": "Basic NeoVIN decode response for a 2018 Toyota Camry",
                    "example": {
                        "vin": "4T1B11HK5JU123456",
                        "year": 2018,
                        "make": "Toyota",
                        "model": "Camry",
                        "trim": "LE",
                        "version": "Camry LE 4dr Sedan",
                        "engine": "4 Cylinder",
                        "transmission": "Automatic",
                        "drivetrain": "FWD",
                        "fuel_type": "Gasoline",
                        "doors": 4,
                        "body_type": "Sedan",
                        "city_mpg": 24,
                        "highway_mpg": 33,
                        "msrp": 24095.00,
                        "listing_confidence": "High",
                        "trim_confidence": "High"
                    }
                },
                "detailed_response": {
                    "description": "Detailed response with options and features",
                    "includes": [
                        "Complete feature list",
                        "Installed options with MSRP",
                        "Available options not installed",
                        "Interior and exterior colors",
                        "Package codes and descriptions"
                    ]
                }
            },
            "common_use_patterns": [
                {
                    "pattern": "Vehicle Identification",
                    "description": "Quick identification of basic vehicle specs",
                    "parameters": {"vin": "required_only"}
                },
                {
                    "pattern": "Complete Vehicle Profile",
                    "description": "Full vehicle specification with all available data",
                    "parameters": {
                        "vin": "required",
                        "include_generic": True,
                        "include_avl_opts": True
                    }
                },
            ],
            "error_handling": {
                "invalid_vin": {
                    "description": "Response when VIN is invalid or not 17 characters",
                    "example": {
                        "error": "Invalid VIN",
                        "message": "VIN must be exactly 17 characters long"
                    }
                },
                "vin_not_found": {
                    "description": "Response when VIN cannot be decoded",
                    "example": {
                        "error": "VIN not found",
                        "message": "Unable to decode the provided VIN"
                    }
                }
            }
        }
        
        import json
        return json.dumps(examples, indent=2)
