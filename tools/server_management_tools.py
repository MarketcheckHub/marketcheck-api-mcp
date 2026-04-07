"""
MCP Tools for server management and information
"""
import logging
import json
from fastmcp import FastMCP
from services import get_service_registry

logger = logging.getLogger(__name__)


def register_server_management_tools(mcp: FastMCP):
    """Register server management tools with the MCP server"""
    
    @mcp.tool()
    def get_server_info() -> str:
        """
        Get information about the server.
        
        Returns:
            JSON string with server capabilities
        """
        server_info = {
            "server_name": "Marketcheck MCP Server",
            "version": "1.0.0",
            "description": "Modular MCP server supporting car search and other automotive APIs",
            "authentication": "disabled",
            "base_endpoints": {
                "/search/car/active": "Search for active car listings with all filters",
                "/search/car/recents": "Search expired/sold dealer inventories from last 90 days for market analysis (does NOT include active listings)",
                "/predict/car/us/marketcheck_price/comparables": "Predict car price with comparable vehicles",
                "/history/car/{vin}": "Get online listing history for a car by VIN",
            },
            "services": get_service_registry().get_all_services_info(),
            "tools": [
                "search_active_cars",
                "search_past_90_days",
                "predict_price_with_comparables",
                "get_car_history",
                "decode_vin_neovin",
                "get_server_info"
            ],
            "resources": [
                "car://search/active",
                "car://search/facets",
                "recent://search/info",
                "recent://search/sales_stats/examples",
                "recent://search/facets",
                "recent://search/examples",
                "recent://search/dealer/{dealer_id}",
                "price://predict/info",
                "price://predict/vin/{vin}",
                "price://predict/examples",
                "history://car/info",
                "history://car/vin/{vin}",
                "history://examples",
            ],
            "instructions": {
                "critical_workflow": [
                    "🚨 MANDATORY WORKFLOW: Before using ANY filter parameters in search_active_cars, you MUST follow this exact two-step process:",
                    "STEP 1: Call search_active_cars with ONLY the 'facets' parameter to validate available filter values",
                    "STEP 2: Use the exact facet values returned in Step 1 for your actual search call",
                    "⚠️ CRITICAL: Never assume filter values like 'Hybrid', 'Electric', 'Gas', etc. Always validate through facets first.",
                    "🔍 Example workflow:",
                    "  - First call: search_active_cars(facets='powertrain_type', rows=1, state='NY')",
                    "  - Examine returned facets: {'powertrain_type': [{'item': 'HEV', 'count': 18058}, {'item': 'PHEV', 'count': 6004}]}",
                    "  - Second call: search_active_cars(powertrain_type='HEV,PHEV', state='NY')",
                    "📋 Fields that REQUIRE facet validation: powertrain_type, trim, body_type, drivetrain, fuel_type, transmission, make, model, exterior_color, interior_color",
                    "❌ WRONG: search_active_cars(fuel_type='Hybrid')",
                    "✅ CORRECT: First get facets, then use validated values like 'Electric / Unleaded' or 'HEV'"
                ],
                "general": [
                    "Provide the response in markdown format.",
                    "Maximum 5 rows are allowed for search tools to optimize performance.",
                    "Always validate VIN format (17 characters) before making VIN-based API calls.",
                    "Use location-based filtering (city, state, zip, radius) for geographical searches.",
                    "Combine multiple filters for more precise results (e.g., make + model + year + price_range)."
                ],
                "search_tools": [
                    "Use search_active_cars for currently available inventory listings.",
                    "Use search_past_90_days for historical/sold inventory analysis (NOT for active listings).",
                    "Both search_active_cars and search_past_90_days support dealer_id filtering for dealer-specific searches.",
                    "Format price ranges as 'min-max' (e.g., '20000-50000'), year ranges as 'min-max' (e.g., '2019-2023').",
                    "search_past_90_days requires at least one location filter: city, state, zip, dealer_id, or coordinates+radius.",
                    "For geo queries in search_past_90_days, radius cannot exceed 100 miles."
                ],
                "price_prediction": [
                    "predict_price_with_comparables requires a valid 17-character VIN.",
                    "Default location is Des Moines, IA (ZIP: 50501) if no location specified.",
                    "Default mileage is 50,000 miles if not specified.",
                    "Dealer type options: 'franchise' (default) or 'independent'.",
                    "Provide city/state OR zip code for location-based pricing."
                ],
                "car_history": [
                    "get_car_history tracks online listing history for a specific VIN.",
                    "Results are sorted by listing date/last seen date in descending order by default.",
                    "Use sort_order parameter to change sorting (asc/desc).",
                    "Specify fields parameter to limit returned data and improve performance."
                ],
                "vin_decoding": [
                    "decode_vin_neovin provides comprehensive vehicle specifications from VIN.",
                    "Returns detailed info: trim, engine, transmission, features, MSRP, options, dimensions.",
                    "Set include_generic=true to include generic vehicle data."
                ],
                "best_practices": [
                    "Start with broad searches, then narrow down with additional filters.",
                    "Use facets to understand available filter values before applying specific filters.",
                    "Combine location + vehicle specs + price range for optimal results.",
                    "For market analysis, use both active and historical search tools."
                ],
                "common_workflows": [
                    "Market Research: Use search_active_cars with facets → narrow with filters → analyze with price prediction.",
                    "Vehicle Valuation: decode_vin_neovin → predict_price_with_comparables → get_car_history for context.",
                    "Dealer Analysis: search_past_90_days with dealer_id for specific dealer inventory analysis.",
                    "Competitive Analysis: search_active_cars by location → filter by make/model → compare pricing."
                ]
            },
        }
        
        return json.dumps(server_info, indent=2)