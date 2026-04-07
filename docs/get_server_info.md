# Tool: `get_server_info`

Retrieve comprehensive information about the MarketCheck MCP server — its capabilities, available tools, resources, endpoints, and usage instructions.

---

## Overview

| Property | Value |
|---|---|
| No parameters | This tool takes no input |
| Purpose | Discovery, orientation, workflow guidance |

---

## Parameters

None. Call with no arguments:

```
get_server_info()
```

---

## Returns

JSON object containing:

| Field | Description |
|---|---|
| `server_name` | Server display name |
| `version` | Server version |
| `description` | Server description |
| `authentication` | Authentication method |
| `base_endpoints` | Map of API endpoint paths to descriptions |
| `services` | List of all registered services with their metadata |
| `tools` | List of all available tool names |
| `resources` | List of all available resource URIs |
| `instructions` | Detailed usage guidance including critical workflows, best practices, and common patterns |

### Instructions Object

The `instructions` field contains categorized guidance:

| Key | Contents |
|---|---|
| `critical_workflow` | Mandatory 2-step facets-first validation process for search tools |
| `general` | General usage rules (response format, VIN validation, location filtering) |
| `search_tools` | Guidance on when to use active vs. historical search, location requirements |
| `price_prediction` | VIN requirements, default location, dealer type options |
| `car_history` | History sort order, field selection, pagination |
| `vin_decoding` | `include_generic` guidance |
| `best_practices` | Start broad → narrow down strategy, facets usage |
| `common_workflows` | Named workflows: market research, vehicle valuation, dealer analysis, competitive analysis |

---

## Use Cases

### Discover server capabilities on first use
```
get_server_info()
```

Use this as a first call when integrating with the server to understand:
- What tools are available
- What resources can be accessed
- How to use the tools correctly
- Common workflow patterns
