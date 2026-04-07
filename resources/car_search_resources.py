"""
MCP Resources for car search operations
"""
from fastmcp import FastMCP
from services import get_service_registry
from services.car_search import CarSearchService


def register_car_search_resources(mcp: FastMCP):
    """Register car search resources with the MCP server"""
    
    car_service = get_service_registry().get_service("car_search")
    assert isinstance(car_service, CarSearchService)
    
    @mcp.resource("car://search/active")
    def get_all_active_cars() -> str:
        """Get all dealer active cars as a resource"""
        return car_service.search_active_cars()

    @mcp.resource("car://search/active/fsbo")
    def get_all_active_fsbo_cars() -> str:
        """Get all active FSBO cars as a resource"""
        return car_service.search_active_cars(seller_type="fsbo")

    @mcp.resource("car://search/active/auction")
    def get_all_active_dealer_cars() -> str:
        """Get all active dealer cars as a resource"""
        return car_service.search_active_cars(seller_type="auction")
    
    @mcp.resource("car://search/facets")
    def get_search_facets() -> str:
        """Get available search facets and filters. When performing vehicle searches, always fetch facets first to get the correct filter values before making the actual search call. Common fields that require facet validation include: powertrain_type, trim, body_type, drivetrain, fuel_type, transmission, make, model, exterior_color, interior_color."""
        facets_info = {
            "available_filters": {
                "basic": ["make", "model", "year", "trim", "body_type", "fuel_type", "drivetrain"],
                "facet_sort": ["count", "index"]
            },
            "usage_note": "When performing vehicle searches, always fetch facets first to get the correct filter values before making the actual search call. Common fields that require facet validation include: powertrain_type, trim, body_type, drivetrain, fuel_type, transmission, make, model, exterior_color, interior_color."
        }
        return car_service.format_response(True, facets_info)
    
    @mcp.resource("car://search/range_facets")
    def get_search_range_facets() -> str:
        """Get available search range facets and filters"""
        range_facets_info = {
            "available_range_facets": ["price", "miles", "dom_active", "dom_180", "dom"]
        }
        return car_service.format_response(True, range_facets_info)

    @mcp.resource("car://search/stats")
    def get_search_stats() -> str:
        """Get search stat filters"""
        stats_info = ["price", "miles", "dom_active", "dom_180", "dom"]
        return car_service.format_response(True, stats_info)