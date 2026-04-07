"""
MCP Resources for recent inventory search operations
"""
import logging
import json
from fastmcp import FastMCP
from services.recent_search import RecentSearchService
from services import get_service_registry

logger = logging.getLogger(__name__)


def register_recent_search_resources(mcp: FastMCP):
    """Register recent search resources with the MCP server"""
    
    recent_service = get_service_registry().get_service("recent_search")
    assert isinstance(recent_service, RecentSearchService)
    
    @mcp.resource("recent://search/info")
    def get_recent_search_info() -> str:
        """Get information about recent inventory search capabilities"""
        info = {
            "endpoint": "/search/car/recents",
            "description": "Recent inventory search endpoint serves EXPIRED listings from last 90 days ONLY",
            "important_note": "This endpoint does NOT include active listings - use /search/car/active for currently available inventory",
            "purpose": "Provides market analysis and historical trends from expired listings for analytical use cases",
            "listing_behavior": {
                "vin_vs_listing_id": "A single VIN can have multiple listings, each with a unique listing ID. The listing ID changes when there are changes in price or miles of the VIN.",
                "expired_vs_sold": "When expired=false, it shows listings for VINs that are currently active in the market (not sold yet), but the specific listing is expired. The latest/current listing for that VIN is present in the active search API. When sold=true, it only shows sold VIN listings. Only one listing is marked sold per VIN",
                "disclaimer": "IMPORTANT: Recent search shows historical listings (expired listing IDs) even for VINs that are still active. For current active listings of the same VIN, use the active search API."
            },
            "restrictions": [
                "Due to performance reasons, Recent Inventory endpoint is more restrictive than Search endpoint",
                "Does not accept request for facets, stats and range_facets in a single call",
                "To get facets/stats/range_facets data you need to make multiple queries with single field at a time",
                "IMPORTANT: Requesting multiple aggregation types (facets, stats, range_facets) together will result in validation error with code 400: 'Please request only one out of these (facets, stats, range_facets)'",
                "Queries need to be narrow and include one of: City, State, ZIP, (latitude+longitude+radius), source, or dealer_id",
                "In geo spatial queries, radius cannot be greater than 100",
                "Charged at higher rates than active Search endpoint"
            ],
            "use_cases": [
                "Get dealer expired/sold inventory from last 90 days",
                "Calculate average prices for recently sold vehicles",
                "Analyze DOM (Days on Market) for expired listings",
                "Get sold/expired listings for market intelligence",
                "Owned dealer sales analysis and turnover patterns"
            ]
        }
        return json.dumps(info, indent=2)
    
    @mcp.resource("recent://search/facets")
    def get_recent_search_facets() -> str:
        """Get information about facets available in recent search"""
        facets_info = {
            "note": "Recent Inventory endpoint does not accept facets, stats and range_facets in a single call",
            "usage": "Make separate requests with single field at a time",
            "field_facets": [
                "year", "make", "model", "trim", "drivetrain", "transmission", 
                "cylinders", "fuel_type", "body_type", "body_subtype", "vehicle_type",
                "doors", "engine", "engine_size", "engine_block", "source",
                "seller_name_o", "seller_name", "dealer_id", "dealership_group_name",
                "city", "zip", "interior_color", "exterior_color",
                "base_interior_color", "base_exterior_color", "carfax_1_owner",
                "carfax_clean_title", "seating_capacity",
                "msa_code", "high_value_features", "options_packages", "version"
            ],
            "range_facets": [
                "price", "miles", "dom", "dom_180", "dom_active", "dos_active",
                "msrp", "highway_mpg", "city_mpg", "lease_term", "lease_emp",
                "lease_down_payment", "finance_loan_term", "finance_loan_apr",
                "finance_emp", "finance_down_payment"
            ],
            "stats_fields": [
                "price", "miles", "msrp", "dom", "dom_180", "dom_active",
                "highway_mpg", "city_mpg", "all lease and finance fields"
            ]
        }
        return json.dumps(facets_info, indent=2)
    
    @mcp.resource("recent://search/examples")
    def get_recent_search_examples() -> str:
        """Get example use cases for recent inventory search"""
        examples = {
            "get_dealers_inventory": {
                "description": "Get last 90 days expired/sold listings for a particular dealer or source",
                "example_params": {
                    "source": "example-dealer.com",
                    "facets": "make"
                },
                "note": "Using facets we can get all makes that were on dealer lot in past 90 days (expired/sold)"
            },
            "get_average_price": {
                "description": "Get price stats for sold Ford F-150s in Houston Texas from recent expired inventory",
                "example_params": {
                    "make": "Ford",
                    "model": "F-150", 
                    "city": "Houston",
                    "state": "TX",
                    "price_range": "1000-150000",
                    "stats": "price"
                },
                "note": "price_range parameter helps get only expired listings with valid price data for sold vehicle analysis"
            },
            "get_dom_ranges": {
                "description": "Get DOM ranges for Chevrolet Silverado in NY with discount analysis",
                "example_params": {
                    "make": "Chevrolet",
                    "model": "Silverado",
                    "state": "NY",
                    "range_facets": "dom"
                },
                "note": "Shows how long most cars stay on market before going offline"
            },
            "get_sold_listings": {
                "description": "Get only sold listings from last 7 days",
                "example_params": {
                    "city": "Los Angeles",
                    "state": "CA", 
                    "sold": "true"
                },
                "note": "Use sold=true to get sold listings for sales analysis"
            },
            "get_owned_inventory": {
                "description": "Get dealer's own inventory (attributed to them)",
                "example_params": {
                    "dealer_id": "12345",
                    "owned": "true"
                },
                "note": "owned=true returns only listings attributed to that dealer"
            }
        }
        return json.dumps(examples, indent=2)
    
    @mcp.resource("recent://search/dealer/{dealer_id}")
    def get_dealer_recent_inventory(dealer_id: str) -> str:
        """Get recent inventory for a specific dealer"""
        try:
            # Use the service to get dealer inventory
            result = recent_service.search_recent_cars(
                dealer_id=dealer_id,
                rows=5,
                facets="make,model"
            )
            
            return result
            
        except Exception as e:
            logger.error(f"Error getting dealer inventory: {e}")
            return json.dumps({
                "error": f"Failed to get dealer inventory: {str(e)}"
            }, indent=2)

    @mcp.resource("recent://search/sales_stats/examples")
    def get_recents_sales_stats_examples() -> str:
        """Get examples for recent sales stats"""
        examples = {
            "get_sales_stats": {
                "description": "Get sales stats for recent inventory",
                "example_params": {
                    "city": "San Francisco",
                    "state": "CA",
                    "stats": "price,miles,dom"
                },
                "note": "Returns average price, miles and DOM for sold vehicles in the specified location"
            },
            "get_sales_stats_by_make": {
                "description": "Get sales stats by make",
                "example_params": {
                    "make": "Toyota",
                    "stats": "price,miles"
                },
                "note": "Returns average price and miles for sold Toyota vehicles"
            }
        }
        return json.dumps(examples, indent=2)