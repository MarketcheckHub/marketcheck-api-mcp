# MarketCheck MCP Server — Tool Reference

The MarketCheck MCP Server exposes automotive market data through a set of tools backed by the [MarketCheck API](https://www.marketcheck.com/). It supports US, Canada, and UK markets with active inventory search, historical/sold data analysis, price prediction, VIN decoding, and car history.

---

## Quick Start

```
# 1. Discover server capabilities
get_server_info()

# 2. Explore available filter values before searching
search_active_cars(facets="make,model,body_type,powertrain_type", rows=1, state="CA")

# 3. Search with validated values
search_active_cars(make="Toyota", powertrain_type="BEV", state="CA", rows=10)
```

> **Critical Rule:** Always use the `facets` parameter to discover exact field values before filtering on categorical fields. Never assume values like `"Hybrid"`, `"Electric"`, etc. — the API uses specific normalized values.

---

## Tools

### US/Canada Tools

| Tool | Purpose | Doc |
|---|---|---|
| [`search_active_cars`](#search_active_cars) | Search currently active car listings (US/CA) | [→ Full Reference](./search_active_cars.md) |
| [`search_past_90_days`](#search_past_90_days) | Search expired/sold listings from last 90 days (US/CA) | [→ Full Reference](./search_past_90_days.md) |
| [`predict_price_with_comparables`](#predict_price_with_comparables) | Predict vehicle market price + comparable listings | [→ Full Reference](./predict_price_with_comparables.md) |
| [`get_car_history`](#get_car_history) | Get a vehicle's online listing history by VIN | [→ Full Reference](./get_car_history.md) |
| [`decode_vin_neovin`](#decode_vin_neovin) | Decode VIN for full vehicle specifications | [→ Full Reference](./decode_vin_neovin.md) |

### UK Tools

| Tool | Purpose | Doc |
|---|---|---|
| [`search_uk_active_cars`](#search_uk_active_cars) | Search currently active car listings (UK) | [→ Full Reference](./search_uk_active_cars.md) |
| [`search_uk_recent_cars`](#search_uk_recent_cars) | Search expired/sold listings from last 90 days (UK) | [→ Full Reference](./search_uk_recent_cars.md) |

### Utility

| Tool | Purpose | Doc |
|---|---|---|
| [`get_server_info`](#get_server_info) | Server capabilities, tool list, and usage guidance | [→ Full Reference](./get_server_info.md) |

---

## Tool Summaries

### `search_active_cars`

Search for cars **currently listed for sale** in the US and Canada.

**Key parameters:**
- `make`, `model`, `year`, `trim`, `body_type` — vehicle specs
- `powertrain_type` — recommended over `fuel_type` (values: `Combustion`, `BEV`, `HEV`, `MHEV`, `PHEV`, `FCEV`, `EREV`)
- `zip` / `city` + `state` / `latitude` + `longitude` + `radius` — location
- `price_range`, `miles_range` — price/mileage filters (format: `"min-max"`)
- `seller_type` — `"dealer"` (default), `"fsbo"`, `"auction"`
- `facets` — discover available field values (syntax: `"field_name|offset|limit"`)
- `rows` — default 5, max 50
- `dealer_id`, `mc_dealership_group_name` — dealer-specific filters

**MCP-only params:** `fetch_all_photos`, `include_dealer_object`, `include_mc_dealership_object`, `include_build_object`

[→ Full Reference](./search_active_cars.md)

---

### `search_past_90_days`

Search **expired and sold** listings from the last 90 days in US/Canada.

> **Not for active inventory.** Use `search_active_cars` for live listings.

**Key parameters:**
- Same vehicle filters as `search_active_cars`
- **Location required:** `city`, `state`, `zip`, `dealer_id`, `source`, or `lat+lon+radius`
- `radius` — max 100 miles for geo queries
- `sold` — filter to confirmed sold listings
- `expired` — filter by expiry status
- `facets`, `stats`, `range_facets` — use in **separate** calls (cannot combine)

**MCP-only params:** `fetch_all_photos`, `include_dealer_object`, `include_mc_dealership_object`, `include_build_object`

[→ Full Reference](./search_past_90_days.md)

---

### `predict_price_with_comparables`

Predict a vehicle's **market price** using its VIN, along with comparable active listings.

**Parameters:**

| Parameter | Type | Default | Notes |
|---|---|---|---|
| `vin` | string | — | **Required**, 17 chars |
| `miles` | int | `50000` | Total mileage |
| `dealer_type` | string | `"franchise"` | `"franchise"` or `"independent"` |
| `zip` | string | `"50501"` | Des Moines, IA default |
| `city` + `state` | string | — | Overrides zip when both provided |
| `is_certified` | bool | `false` | CPO flag |

[→ Full Reference](./predict_price_with_comparables.md)

---

### `get_car_history`

Get a vehicle's **online listing history** — all past listings, prices, and dealers — by VIN.

**Parameters:**

| Parameter | Type | Default | Notes |
|---|---|---|---|
| `vin` | string | — | **Required**, 17 chars |
| `fields` | string | — | Comma-separated fields to return |
| `page` | int | `1` | Pagination |
| `sort_order` | string | `"asc"` | `"asc"` or `"desc"` |

[→ Full Reference](./get_car_history.md)

---

### `decode_vin_neovin`

Decode a VIN to get **comprehensive vehicle specifications** — trim, engine, options, MSRP, dimensions, and more.

**Parameters:**

| Parameter | Type | Default | Notes |
|---|---|---|---|
| `vin` | string | — | **Required**, 17 chars |
| `include_generic` | bool | `false` | Include generic vehicle data |

[→ Full Reference](./decode_vin_neovin.md)

---

### `search_uk_active_cars`

Search for cars **currently listed for sale in the UK**.

**UK-specific parameters (beyond standard search):**
- `vrm` / `vehicle_registration_mark` — number plate search
- `vehicle_registration_date_range` — registration date range
- `insurance_group` — UK insurance group
- `num_owners` — number of previous owners
- `fca_status` — FCA authorization status
- `write_off_category` / `exclude_write_off_category` — write-off filter
- `ulez_compliant` — ULEZ compliant filter
- `co2_emissions` — CO2 emissions filter
- `ev_battery_type`, `ev_battery_capacity_range`, `ev_vehicle_range` — EV-specific filters
- `combined_mpg_range`, `performance_co2_range` — efficiency filters
- `country` — `"uk"`, `"england"`, `"scotland"`, `"northern ireland"`, `"wales"`

[→ Full Reference](./search_uk_active_cars.md)

---

### `search_uk_recent_cars`

Search **expired and sold** UK listings from the last 90 days.

> **Not for active inventory.** Use `search_uk_active_cars` for live UK listings.

Supports all UK-specific filters from `search_uk_active_cars` plus:
- `sold`, `expired` — status filters
- `car_include_lease`, `car_include_finance` — finance/lease filters
- `dealer_name`, `dealership_group_name` — dealer name filters

[→ Full Reference](./search_uk_recent_cars.md)

---

### `get_server_info`

Returns server metadata, full tool list, resource URIs, and detailed usage instructions.

No parameters required. Use this for discovery or orientation.

[→ Full Reference](./get_server_info.md)

---

## Common Workflows

### Vehicle Valuation
```
1. decode_vin_neovin(vin="...")               # Confirm specs
2. predict_price_with_comparables(vin="...", miles=..., zip="...")  # Get price + comparables
3. get_car_history(vin="...")                  # Review price history
```

### Market Research
```
1. search_active_cars(facets="make,model,powertrain_type", state="CA", rows=1)  # Discover values
2. search_active_cars(make="Toyota", powertrain_type="BEV", state="CA")         # Targeted search
3. search_active_cars(make="Toyota", model="RAV4", stats="price,dom", rows=1)   # Market stats
```

### Dealer Analysis
```
1. search_past_90_days(dealer_id="123456", stats="dom", rows=1)     # DOM stats
2. search_past_90_days(dealer_id="123456", sold=true, rows=20)      # Recent sales
3. search_active_cars(dealer_id="123456", rows=20)                  # Current inventory
```

### UK Research
```
1. search_uk_active_cars(facets="make,fuel_type,body_type", rows=1)  # Discover values
2. search_uk_active_cars(fuel_type="Electric", ulez_compliant="true", city="London")
3. search_uk_recent_cars(country="england", make="BMW", sold=true)   # Recent BMW sales
```

---

## Parameter Patterns

### Range Formats
- **Price/miles/year:** `"min-max"` → e.g., `"20000-50000"`, `"2019-2023"`, `"0-30000"`
- **Date ranges:** `YYYYMMDD-YYYYMMDD` → e.g., `"20240101-20241231"`
- **Days ranges:** `"max-min"` → e.g., `"30-10"` means "10 to 30 days ago"

### Facets Syntax
```
facets="field_name|offset|limit|min_count"
# Examples:
facets="make|0|60"           # Top 60 makes
facets="make|0|60|2"         # Top 60 makes with ≥2 listings
facets="high_value_features|0|1000"  # All high-value features
```

---

## MCP Server-Only Parameters

These parameters are processed by the MCP server layer and **not forwarded to the API**. They control response verbosity:

| Parameter | Default | Effect |
|---|---|---|
| `fetch_all_photos` | `false` | `false` = 1 photo per listing; `true` = all photos |
| `include_dealer_object` | `false` | Include full dealer details object |
| `include_mc_dealership_object` | `false` | Include full MarketCheck dealership object |
| `include_build_object` | `false` | Include full vehicle build/specs object |

By default, large objects are stripped to reduce token usage. Enable them only when dealer details or full specs are needed.
