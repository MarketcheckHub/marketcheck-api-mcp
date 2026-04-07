"""
MCP Tools for car history operations
"""
from typing import Optional
from fastmcp import FastMCP
from services.car_history import CarHistoryService
from services import get_service_registry
from utils.types import LLMInt
from utils import convert_int_to_string


def register_car_history_tools(mcp: FastMCP):
    """Register car history tools with the MCP server"""
    
    history_service = get_service_registry().get_service("car_history")
    assert isinstance(history_service, CarHistoryService)
    
    @mcp.tool()
    async def get_car_history(
        vin: str,
        fields: Optional[str] = None,
        page: Optional[LLMInt] = None,
        sort_order: Optional[str] = None
    ) -> str:
        """
        Get a car's online listing history by VIN.
        
        The history API returns online listing history for a car identified by its VIN.
        History listings are sorted in the descending order of the listing date / last seen date.
        
        Args:
            vin: Vehicle Identification Number (17 characters, required)
            fields: List of fields to fetch, comma-separated (optional)
            page: Page number to fetch results (default is 1, optional)  
            sort_order: Sort order - asc or desc (default is asc, optional)
            
        Returns:
            JSON string with historical listing data including listing history, prices, and dealer information
        """
        # Prepare parameters, filtering out None values
        params = {
            "vin": vin
        }
        
        if fields is not None:
            params["fields"] = fields
        if page is not None:
            converted_int = convert_int_to_string(page)
            if converted_int is not None:
                params["page"] = converted_int
        if sort_order is not None:
            params["sort_order"] = sort_order
            
        return await history_service.get_car_history(**params)
