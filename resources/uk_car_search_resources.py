"""
MCP Resources for UK car search operations
"""
from fastmcp import FastMCP
from services import get_service_registry
from services.uk_car_search import UKCarSearchService


def register_uk_car_search_resources(mcp: FastMCP):
    """Register UK car search resources with the MCP server"""
    
    uk_car_service = get_service_registry().get_service("uk_car_search")
    assert isinstance(uk_car_service, UKCarSearchService)
    
    @mcp.resource("car://search/uk/active")
    def get_all_active_uk_cars() -> str:
        """Get all active UK cars as a resource"""
        return uk_car_service.search_active_cars()
    
    @mcp.resource("car://search/uk/range_facets")
    def get_uk_search_range_facets() -> str:
        """Get available search range facets and filters for UK market"""
        range_facets_info = {
            "available_range_facets": [
                "price", "miles", "dom", "dom_180", "dom_active", "msrp", "dos_active"
            ],
            "region": "UK"
        }
        return uk_car_service.format_response(True, range_facets_info)

    @mcp.resource("car://search/uk/stats")
    def get_uk_search_stats() -> str:
        """Get available search statistics for UK market"""
        stats_info = {
            "available_stats": [
                "price", "miles", "dom", "dom_180", "dom_active", "msrp", "dos_active"
            ],
            "region": "UK"
        }
        return uk_car_service.format_response(True, stats_info)

    @mcp.resource("car://search/uk/info")
    def get_uk_search_info() -> str:
        """Get UK car search service information and capabilities"""
        return uk_car_service.format_response(True, uk_car_service.get_service_info())
