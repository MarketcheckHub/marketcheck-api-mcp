"""
MCP Tools for NeoVIN decoder operations
"""
from typing import Optional, Dict, Any
from fastmcp import FastMCP
from services.neovin_decoder import NeoVINDecoderService
from services import get_service_registry
from utils.types import LLMBool
from utils import convert_bool_to_string


def register_neovin_decoder_tools(mcp: FastMCP):

    """Register NeoVIN decoder tools with the MCP server"""
    
    neovin_service = get_service_registry().get_service("neovin_decoder")
    assert isinstance(neovin_service, NeoVINDecoderService)
    
    @mcp.tool()
    async def decode_vin_neovin(
        vin: str,
        include_generic: Optional[LLMBool] = None
    ) -> str:
        """
        Get vehicle specifications from NeoVIN decoder by VIN.
        
        Get the basic information on specifications for a car identified by a valid VIN from NeoVIN decoder.
        This provides detailed vehicle specifications including trim, engine, transmission, features, options, 
        MSRP information, and more comprehensive data than standard VIN decoders.
        
        Args:
            vin: Vehicle Identification Number (17 characters, required)
            include_generic: Boolean to include generic data in response (optional, default: False)
            
        Returns:
            JSON string with detailed vehicle specifications from NeoVIN decoder including:
            - Basic vehicle info (year, make, model, trim)
            - Engine and transmission details
            - Dimensions and weight
            - Fuel economy (city/highway MPG)
            - MSRP and pricing information
            - Installed options and packages
            - Available features and equipment
            - Interior/exterior colors
            - Confidence ratings for decoded data
        """
        # Prepare parameters, filtering out None values
        params: Dict[str, Any] = {
            "vin": vin
        }
        
        if include_generic is not None:
            params["include_generic"] = convert_bool_to_string(include_generic)

        return await neovin_service.decode_vin_neovin(**params)
