"""
LLM-safe type annotations for MCP tool parameters.

LLMs frequently send numeric values as strings (e.g., "5" instead of 5).
Instead of monkey-patching jsonschema validators globally, we use Pydantic's
BeforeValidator to coerce string inputs to the correct types at the parameter
level. This is safer, explicit, and won't break on library upgrades.

Usage in tool signatures:
    from utils.types import LLMInt, LLMFloat, LLMBool

    @mcp.tool()
    def my_tool(rows: Optional[LLMInt] = 5, enabled: Optional[LLMBool] = None):
        ...
"""
from typing import Annotated
from pydantic import BeforeValidator


def _coerce_int(v):
    """Coerce string values to int, passthrough others."""
    if v is None:
        return None
    if isinstance(v, bool):
        # bool is a subclass of int in Python; reject it for int fields
        raise ValueError(f"Expected integer, got boolean: {v}")
    if isinstance(v, int):
        return v
    if isinstance(v, str):
        stripped = v.strip()
        if stripped == "":
            return None
        try:
            return int(stripped)
        except ValueError:
            # Try float -> int for values like "5.0"
            try:
                f = float(stripped)
                if f == int(f):
                    return int(f)
            except ValueError:
                pass
            raise ValueError(f"Cannot convert '{v}' to integer")
    if isinstance(v, float):
        return int(v)
    return v


def _coerce_float(v):
    """Coerce string values to float, passthrough others."""
    if v is None:
        return None
    if isinstance(v, bool):
        raise ValueError(f"Expected number, got boolean: {v}")
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        stripped = v.strip()
        if stripped == "":
            return None
        try:
            return float(stripped)
        except ValueError:
            raise ValueError(f"Cannot convert '{v}' to float")
    return v


def _coerce_bool(v):
    """Coerce string values to bool, passthrough others."""
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        lower = v.strip().lower()
        if lower in ("true", "1", "yes"):
            return True
        if lower in ("false", "0", "no", ""):
            return False
        raise ValueError(f"Cannot convert '{v}' to boolean")
    if isinstance(v, (int, float)):
        return bool(v)
    return v


# Annotated types that accept string inputs from LLMs and coerce to native types.
# These produce correct JSON schema types (integer/number/boolean) while allowing
# string inputs through Pydantic's BeforeValidator.
LLMInt = Annotated[int, BeforeValidator(_coerce_int)]
LLMFloat = Annotated[float, BeforeValidator(_coerce_float)]
LLMBool = Annotated[bool, BeforeValidator(_coerce_bool)]
