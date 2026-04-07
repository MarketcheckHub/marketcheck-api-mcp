"""
Common utility functions for the MCP server
"""
from typing import Optional, Dict, Any


def convert_bool_to_string(value: Optional[bool]) -> Optional[str]:
    """
    Convert boolean value to string representation for API calls.
    
    Args:
        value: Boolean value to convert
        
    Returns:
        "true" if value is True, "false" if value is False, None if value is None
    """
    if value is None:
        return None
    return "true" if value else "false"


def convert_int_to_string(value: Optional[int]) -> Optional[str]:
    """
    Convert integer value to string representation for API calls.
    
    Args:
        value: Integer value to convert
        
    Returns:
        String representation of the integer, None if value is None
    """
    if value is None:
        return None
    return str(value)


def prepare_api_params(params: Dict[str, Any], bool_params: Optional[list] = None, int_params: Optional[list] = None) -> Dict[str, Any]:
    """
    Prepare parameters for API calls by converting boolean and integer values to strings.
    
    Args:
        params: Dictionary of parameters
        bool_params: List of parameter names that should be converted from bool to string
        int_params: List of parameter names that should be converted from int to string
        
    Returns:
        Dictionary with boolean and integer parameters converted to strings, None values filtered out
    """
    if bool_params is None:
        bool_params = []
    if int_params is None:
        int_params = []
    
    prepared_params = {}
    
    for key, value in params.items():
        if value is None:
            continue
            
        if key in bool_params and isinstance(value, bool):
            prepared_params[key] = convert_bool_to_string(value)
        elif key in int_params and isinstance(value, int):
            prepared_params[key] = convert_int_to_string(value)
        else:
            prepared_params[key] = value
            
    return prepared_params
