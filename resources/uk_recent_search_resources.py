"""
MCP Resources for UK recent search operations
"""
from fastmcp import FastMCP
from services import get_service_registry
from services.uk_recent_search import UKRecentSearchService


def register_uk_recent_search_resources(mcp: FastMCP):
    """Register UK recent search resources with the MCP server"""
    
    uk_recent_service = get_service_registry().get_service("uk_recent_search")
    assert isinstance(uk_recent_service, UKRecentSearchService)
    
    @mcp.resource("car://search/uk/recents")
    def get_all_recent_uk_cars() -> str:
        """Get all recent/expired UK cars as a resource (last 90 days)"""
        return uk_recent_service.search_recent_cars()


    @mcp.resource("car://search/uk/recents/info")
    def get_uk_recent_search_info() -> str:
        """Get UK recent search service information and capabilities"""
        return uk_recent_service.format_response(True, uk_recent_service.get_service_info())
    
    @mcp.resource("car://search/uk/recents/facets")
    def get_uk_recent_search_facets() -> str:
        """Get available facets for UK recent search. Use this to understand what filter values are available for expired/sold UK listings."""
        facets_info = {
            "available_facets": [
                # Basic vehicle info
                "year", "make", "model", "trim", "body_type", "body_subtype", 
                "vehicle_type", "car_type", "doors", "seating_capacity",
                
                # Engine and drivetrain
                "drivetrain", "transmission", "cylinders", "fuel_type",
                "engine", "engine_size", "engine_aspiration", "engine_block",
                "co2_emissions",
                
                # Colors
                "exterior_color", "interior_color", "base_exterior_color", 
                "base_interior_color",
                
                # Location and dealer
                "city", "state", "seller_type", "source", "seller_name", 
                "dealer_id", "mc_website_id", "dealership_group_name", 
                "mas_code", "dealer_type",
                
                # UK specific
                "insurance_group", "fca_status"
                
                # Location details
                "car_location_seller_name", "car_location_street", 
                "car_location_city", "car_location_county", "car_location_zip"
            ],
            "available_range_facets": [
                "price", "miles", "dom", "dom_180", "dom_active", "msrp",
                "dos_active"
            ],
            "available_stats": [
                "price", "miles", "dom", "dom_180", "dom_active", "msrp",
                "dos_active"
            ],
            "region": "UK",
            "data_type": "recent/expired",
            "usage_note": "These facets apply to UK recent/expired listings from the last 90 days. UK-specific facets include insurance_group, vehicle_registration_mark, fca_status, vrm, and co2_emissions."
        }
        return uk_recent_service.format_response(True, facets_info)
