# server.py
"""
Simplified MCP Server for Marketcheck APIs
Core MCP functionality with metadata endpoints
Authentication is handled by Kong

Type coercion for LLM inputs (string → int/float/bool) is handled via
Pydantic BeforeValidator annotations in utils/types.py, not by monkey-patching
jsonschema. See LLMInt, LLMFloat, LLMBool types.
"""
import sys
import logging
import json
import argparse
from typing import Optional, Literal

from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import JSONResponse
from tools.car_search_tools import register_car_search_tools
from tools.recent_search_tools import register_recent_search_tools
from tools.price_prediction_tools import register_price_prediction_tools
from tools.car_history_tools import register_car_history_tools
from tools.neovin_decoder_tools import register_neovin_decoder_tools
from tools.server_management_tools import register_server_management_tools
from tools.uk_car_search_tools import register_uk_car_search_tools
from tools.uk_recent_search_tools import register_uk_recent_search_tools
from resources.car_search_resources import register_car_search_resources
from resources.recent_search_resources import register_recent_search_resources
from resources.price_prediction_resources import register_price_prediction_resources
from resources.car_history_resources import register_car_history_resources
from resources.neovin_decoder_resources import register_neovin_decoder_resources
from resources.uk_car_search_resources import register_uk_car_search_resources
from resources.uk_recent_search_resources import register_uk_recent_search_resources

# Configure logging for debugging
logging.basicConfig(
    level=logging.DEBUG,  # Changed to DEBUG for more details
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stderr)
    ]
)

# Set specific logger levels for better debugging
logging.getLogger("uvicorn").setLevel(logging.DEBUG)
logging.getLogger("uvicorn.access").setLevel(logging.DEBUG)
logging.getLogger("mcp").setLevel(logging.DEBUG)
logging.getLogger("fastapi").setLevel(logging.DEBUG)
logger = logging.getLogger(__name__)


def create_mcp_server() -> FastMCP:
    """Create MCP server with all tools, resources, and metadata endpoints."""
    logger.info("Creating MarketCheck MCP Server (authentication handled by Kong)")

    # Create an MCP server
    mcp = FastMCP(
        "Marketcheck API Server",
    )
    
    # Register all car search tools and resources
    logger.debug("Registering car search tools...")
    register_car_search_tools(mcp)
    logger.debug("Registering recent search tools...")
    register_recent_search_tools(mcp)
    logger.debug("Registering price prediction tools...")
    register_price_prediction_tools(mcp)
    logger.debug("Registering car history tools...")
    register_car_history_tools(mcp)
    logger.debug("Registering neovin decoder tools...")
    register_neovin_decoder_tools(mcp)
    logger.debug("Registering server management tools...")
    register_server_management_tools(mcp)
    logger.debug("Registering UK car search tools...")
    register_uk_car_search_tools(mcp)
    logger.debug("Registering UK recent search tools...")
    register_uk_recent_search_tools(mcp)

    # Register resources
    logger.debug("Registering car search resources...")
    register_car_search_resources(mcp)
    logger.debug("Registering recent search resources...")
    register_recent_search_resources(mcp)
    logger.debug("Registering price prediction resources...")
    register_price_prediction_resources(mcp)
    logger.debug("Registering car history resources...")
    register_car_history_resources(mcp)
    logger.debug("Registering neovin decoder resources...")
    register_neovin_decoder_resources(mcp)
    logger.debug("Registering UK car search resources...")
    register_uk_car_search_resources(mcp)
    logger.debug("Registering UK recent search resources...")
    register_uk_recent_search_resources(mcp)
    # Add metadata endpoints
    add_metadata_endpoints(mcp)
    
    return mcp


def add_metadata_endpoints(mcp: FastMCP):
    """Add metadata and discovery endpoints to the MCP server."""
    
    # Health check endpoint
    @mcp.custom_route("/health", methods=["GET", "OPTIONS"])
    async def health_check(request: Request):
        """Health check endpoint."""
        
        # Handle CORS preflight requests
        if request.method == "OPTIONS":
            return JSONResponse(
                content={},
                headers={
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type",
                    "Access-Control-Max-Age": "86400"
                }
            )
        
        health_status = {
            "status": "healthy",
            "service": "MarketCheck MCP Resource Server",
            "version": "2.0.0",
            "authentication": "Kong Gateway"
        }
        
        return JSONResponse(
            content=health_status,
            headers={
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type"
            }
        )
    
    # Root endpoint
    @mcp.custom_route("/", methods=["GET", "OPTIONS"])
    async def root_endpoint(request: Request):
        """Root endpoint."""
        
        # Handle CORS preflight requests
        if request.method == "OPTIONS":
            return JSONResponse(
                content={},
                headers={
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type",
                    "Access-Control-Max-Age": "86400"
                }
            )
        
        root_status = {
            "status": "ok", 
            "service": "MarketCheck MCP Resource Server"
        }
        
        return JSONResponse(
            content=root_status,
            headers={
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type"
            }
        )

# Main execution
if __name__ == "__main__":
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="MarketCheck MCP Server (Authentication handled by Kong)")
    parser.add_argument(
        "--mode", 
        choices=["stdio", "streamable-http"], 
        default="stdio",
        help="Transport mode for the MCP server (default: stdio)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port number for HTTP modes (default: 8000)"
    )
    parser.add_argument(
        "--host",
        default="localhost",
        help="Host for HTTP modes (default: localhost)"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )
    
    args = parser.parse_args()
    
    # Set logging level based on debug flag
    if args.debug:
        logging.getLogger().setLevel(logging.DEBUG)
        logging.getLogger("tools").setLevel(logging.DEBUG)
        logging.getLogger("services").setLevel(logging.DEBUG)
    
    # Create and run the MCP server
    try:
        server = create_mcp_server()
        logger.info("All tools and resources registered successfully")

        if args.mode == "stdio":
            logger.info("Starting MarketCheck MCP Server in STDIO mode...")
            logger.info("Server will communicate via standard input/output")
            server.run(transport="stdio")
        else:
            logger.info(f"Starting MarketCheck MCP Server in {args.mode.upper()} mode...")
            logger.info(f"Server listening on {args.host}:{args.port}")
            server.run(transport=args.mode, host=args.host, port=args.port, stateless_http=True)
            
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise