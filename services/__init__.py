"""
Services package for MCP server
"""
from services.registry import ServiceRegistry

# Initialize service registry (delay-loaded)
_service_registry = None

def get_service_registry():
    """Get service registry with lazy initialization"""
    global _service_registry
    if _service_registry is None:
        _service_registry = ServiceRegistry()
    return _service_registry
