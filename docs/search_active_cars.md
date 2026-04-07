# Tool: `search_active_cars`

Search for cars currently listed for sale in the **US and Canada** market.

> **Use this tool for:** Active/live inventory. For expired or sold listings from the last 90 days, use [`search_past_90_days`](./search_past_90_days.md).

---

## Overview

| Property | Value |
|---|---|
| Markets | US, Canada |
| Seller types | `dealer` (default), `fsbo` (private seller), `auction` |
| Default rows | 5 (max 50) |
| API endpoint | `GET /v2/search/car/active` |

---

## Critical Workflow

**Before filtering on categorical fields, always run a facets call first:**

```
# Step 1 – discover available values
search_active_cars(facets="make,model,body_type,powertrain_type", rows=1)

# Step 2 – use exact values returned
search_active_cars(make="Toyota", powertrain_type="HEV,PHEV", state="CA")
```

Fields that require facet validation: `powertrain_type`, `trim`, `body_type`, `drivetrain`, `fuel_type`, `transmission`, `make`, `model`, `exterior_color`, `interior_color`, `high_value_features`, `options_packages`

---

## Parameters

### Seller Type

| Parameter | Type | Default | Description |
|---|---|---|---|
| `seller_type` | string | `"dealer"` | Seller category. Values: `"dealer"`, `"fsbo"` (private), `"auction"` |
| `mc_category` | string | — | MarketCheck seller category. Same 3 values as `seller_type` |

### Vehicle Specifications

| Parameter | Type | Description |
|---|---|---|
| `make` | string | Manufacturer (e.g., `"Toyota"`, `"Ford"`) |
| `model` | string | Model name (e.g., `"Camry"`, `"F-150"`) |
| `year` | int | Model year (e.g., `2022`) |
| `year_range` | string | Year range `"min-max"` (e.g., `"2019-2023"`) |
| `trim` | string | Trim level — use facets to validate values |
| `version` | string | Version/variant |
| `car_type` | string | `"new"`, `"used"`, or `"certified"` |
| `body_type` | string | Body style — use facets to validate (e.g., `"SUV"`, `"Sedan"`) |
| `body_subtype` | string | Body subtype, comma-separated |
| `vehicle_type` | string | Vehicle category |
| `powertrain_type` | string | **Recommended over `fuel_type`.** Values: `"Combustion"`, `"HEV"`, `"MHEV"`, `"BEV"`, `"PHEV"`, `"FCEV"`, `"EREV"` |
| `fuel_type` | string | Fuel type. **Warning:** non-normalized values — use facets first or prefer `powertrain_type` |
| `drivetrain` | string | Drivetrain (e.g., `"AWD"`, `"FWD"`) — use facets to validate |
| `transmission` | string | Transmission — use facets to validate |
| `engine` | string | Engine description — use facets to validate |
| `engine_size` | string | Engine displacement, comma-separated |
| `engine_size_range` | string | Engine size range `"min-max"` (e.g., `"1.0-2"`) |
| `engine_aspiration` | string | Engine aspiration, comma-separated |
| `engine_block` | string | Engine block type, comma-separated |
| `cylinders` | int | Number of cylinders (e.g., `4`, `6`, `8`) |
| `doors` | int | Number of doors (e.g., `2`, `4`) |
| `seating_capacity` | int | Number of seats (e.g., `5`, `7`) |

### Color Filters

| Parameter | Type | Description |
|---|---|---|
| `exterior_color` | string | Exterior color, comma-separated (use facets to discover values) |
| `interior_color` | string | Interior color, comma-separated |
| `base_exterior_color` | string | Normalized base exterior color |
| `base_interior_color` | string | Normalized base interior color |
| `base_ext_color` | string | Alias for `base_exterior_color` |
| `base_int_color` | string | Alias for `base_interior_color` |

### Location Filters

| Parameter | Type | Description |
|---|---|---|
| `zip` | string | ZIP code |
| `city` | string | City name |
| `state` | string | 2-letter state code |
| `country` | string | Country code |
| `latitude` | float | Latitude (-90 to 90) |
| `longitude` | float | Longitude (-180 to 180) |
| `radius` | int | Search radius in miles |
| `msa_code` | string | Metropolitan Statistical Area code |

### Price & Mileage Filters

| Parameter | Type | Description |
|---|---|---|
| `price_range` | string | Price range `"min-max"` (e.g., `"20000-50000"`) |
| `msrp_range` | string | MSRP range `"min-max"` |
| `miles_range` | string | Mileage range `"min-max"` (e.g., `"0-30000"`) |
| `price_change` | string | Filter by positive/negative price change |
| `price_change_range` | string | Price change range `"min-max"` |

### MPG Filters

| Parameter | Type | Description |
|---|---|---|
| `city_mpg_range` | string | City MPG range `"min-max"` |
| `highway_mpg_range` | string | Highway MPG range `"min-max"` |

### Market Timing Filters

| Parameter | Type | Description |
|---|---|---|
| `dom_range` | string | Days on Market range `"min-max"` |
| `dom_active_range` | string | Active Days on Market range `"min-max"` |
| `dom_180_range` | string | Last 180 Days on Market range `"min-max"` |
| `dos_active_range` | string | Active Days on Site range `"min-max"` |
| `first_seen_days` | string | First seen days `"max-min"` (e.g., `"30-10"` = 10 to 30 days ago) |
| `first_seen_range` | string | First seen date range `YYYYMMDD-YYYYMMDD` |
| `first_seen_at_source_days` | string | First seen at source days `"max-min"` |
| `first_seen_at_source_range` | string | First seen at source date range `YYYYMMDD-YYYYMMDD` |
| `first_seen_at_mc_days` | string | First seen at MarketCheck days `"max-min"` |
| `first_seen_at_mc_range` | string | First seen at MarketCheck date range `YYYYMMDD-YYYYMMDD` |
| `last_seen_days` | string | Last seen days `"max-min"` (e.g., `"3-1"` = 1 to 3 days ago) |
| `last_seen_range` | string | Last seen date range `YYYYMMDD-YYYYMMDD` |
| `active_inventory_date_range` | string | Active within date range `YYYYMMDD-YYYYMMDD` |

### Vehicle Identification

| Parameter | Type | Description |
|---|---|---|
| `vin` | string | Single 17-character VIN |
| `vins` | string | Comma-separated VINs (max 10) |
| `taxonomy_vins` | string | Comma-separated 10-character taxonomy VINs |

### Combination Filters

| Parameter | Type | Description |
|---|---|---|
| `ymmt` | string | Comma-separated `Year\|Make\|Model\|Trim` combinations |
| `ymm` | string | Year-Make-Model from autocomplete API |
| `mm` | string | Make-Model from autocomplete API |
| `match` | string | Exact match fields (year, make, model, trim) |

### Features & Options

| Parameter | Type | Description |
|---|---|---|
| `high_value_features` | string | Filter by high-value features (intersection). **Use `facets="high_value_features\|0\|1000"` first** |
| `options_packages` | string | Filter by options packages (intersection). **Use `facets="options_packages\|0\|1000"` first** |
| `exclude_high_value_features` | string | Exclude listings with these HVFs |
| `exclude_options_packages` | string | Exclude listings with these options packages |

### Carfax Filters

| Parameter | Type | Description |
|---|---|---|
| `carfax_1_owner` | string | One-owner vehicles only |
| `carfax_clean_title` | string | Clean title vehicles only |

### Finance & Lease Filters

| Parameter | Type | Description |
|---|---|---|
| `include_finance` | bool | Include only listings with finance options |
| `include_lease` | bool | Include only listings with lease options |
| `finance_loan_apr` | string | Finance APR filter |
| `finance_loan_term` | string | Finance loan term filter |
| `finance_emp` | string | Finance estimated monthly payment filter |
| `finance_down_payment` | string | Finance down payment filter |
| `finance_down_payment_per` | string | Finance down payment percentage filter |
| `lease_term` | string | Lease term filter |
| `lease_emp` | string | Lease estimated monthly payment filter |
| `lease_down_payment` | string | Lease down payment filter |

### Dealer & Source Filters

| Parameter | Type | Description |
|---|---|---|
| `dealer_id` | string | Filter by specific dealer ID |
| `dealer_type` | string | `"franchise"` or `"independent"` |
| `source` | string | Filter by source URL |
| `stock_no` | string | Filter by stock number |
| `vdp_url` | string | Filter by vehicle detail page URL |

### MarketCheck Dealer Identifiers

| Parameter | Type | Description |
|---|---|---|
| `mc_website_id` | string | MarketCheck website ID |
| `mc_dealer_id` | string | MarketCheck dealer ID |
| `mc_location_id` | string | MarketCheck location ID |
| `mc_rooftop_id` | string | MarketCheck rooftop ID |
| `mc_dealership_group_id` | string | MarketCheck dealership group ID |
| `mc_dealership_group_name` | string | MarketCheck dealership group name |
| `mc_sub_dealership_group_id` | string | MarketCheck sub-dealership group ID |
| `mc_sub_dealership_group_name` | string | MarketCheck sub-dealership group name |

### Deduplication & Exclusion

| Parameter | Type | Description |
|---|---|---|
| `dedup` | bool | Return results with `is_searchable` flag regardless of dealer/source |
| `nodedup` | bool | Return results without `is_searchable` (multiple listings per VIN) |
| `exclude_certified` | bool | Exclude certified vehicles |
| `exclude_make` | string | Comma-separated makes to exclude |
| `exclude_dealer_ids` | string | Comma-separated dealer IDs to exclude |
| `exclude_mc_website_ids` | string | Comma-separated MC website IDs to exclude |
| `exclude_sources` | string | Comma-separated sources to exclude |

### Listing Filters

| Parameter | Type | Description |
|---|---|---|
| `in_transit` | bool | Include only in-transit vehicles |
| `owned` | bool | Return only dealer-owned inventory (use with `dealer_id`) |
| `include_non_vin_listings` | bool | Include listings without VIN (default: false) |
| `include_preferred_dealer_flag` | bool | Add preferred dealer flag to results |
| `preferred_dealers` | bool | Add preferred dealers flag |
| `preferred_dealers_only` | bool | Show only preferred dealers |
| `include_relevant_links` | bool | Include relevant links in response |
| `photo_links` | bool | Return only listings with photos |
| `photo_links_cached` | bool | Return only listings with cached photos |
| `min_photo_links` | string | Minimum number of photo links |
| `min_photo_links_cached` | string | Minimum number of cached photo links |
| `inventory_count_range` | string | Dealer inventory count range |
| `plot` | bool | Return ~25k coordinate records for mapping |

### Sorting & Pagination

| Parameter | Type | Default | Description |
|---|---|---|---|
| `rows` | int | `5` | Results per page (max 50) |
| `start` | int | `0` | Pagination offset |
| `sort_by` | string | — | Sort field: `dist`, `price`, `miles`, `msrp`, `dom`, `dom_180`, `dom_active`, `dos_active`, `highway_mpg`, `city_mpg`, `last_seen`, `first_seen`, `lease_term`, `lease_emp`, `lease_down_payment`, `finance_loan_term`, `finance_loan_apr`, `finance_emp`, `finance_down_payment`, `price_change_percent` |
| `sort_order` | string | `"asc"` | `"asc"` or `"desc"` |

### Response Configuration (Facets & Stats)

| Parameter | Type | Description |
|---|---|---|
| `facets` | string | Field facets. Syntax: `field_name\|offset\|limit\|min_count` (e.g., `"make\|0\|60\|2"`) |
| `facet_sort` | string | Facet sort: `"count"` (default) or `"index"` (alphabetical) |
| `range_facets` | string | Comma-separated numeric fields for range facets |
| `stats` | string | Comma-separated fields for statistics generation |

### MCP Server-Only Parameters

These parameters control response size and are **not** passed to the API.

| Parameter | Type | Default | Description |
|---|---|---|---|
| `fetch_all_photos` | bool | `false` | When `false`, limits to 1 photo per listing to reduce token usage |
| `include_dealer_object` | bool | `false` | Include full dealer object in each listing |
| `include_mc_dealership_object` | bool | `false` | Include full mc_dealership object in each listing |
| `include_build_object` | bool | `false` | Include full build/specs object in each listing |

#### `dealer` object fields (when `include_dealer_object=true`)
`id`, `website`, `name`, `dealer_type`, `street`, `city`, `state`, `country`, `latitude`, `longitude`, `zip`, `phone`, `seller_email`, `dealership_group_name`, `msa_code`

#### `mc_dealership` object fields (when `include_mc_dealership_object=true`)
`mc_website_id`, `mc_dealer_id`, `mc_location_id`, `mc_rooftop_id`, `mc_dealership_group_id`, `mc_dealership_group_name`, `mc_sub_dealership_group_id`, `mc_sub_dealership_group_name`, `mc_category`, `website`, `name`, `dealer_type`, `street`, `city`, `state`, `country`, `latitude`, `longitude`, `zip`, `msa_code`, `phone`

#### `build` object fields (when `include_build_object=true`)
`year`, `make`, `model`, `trim`, `version`, `body_type`, `vehicle_type`, `transmission`, `drivetrain`, `fuel_type`, `engine`, `engine_size`, `engine_block`, `doors`, `cylinders`, `made_in`, `overall_height`, `overall_length`, `overall_width`, `std_seating`, `highway_mpg`, `city_mpg`, `powertrain_type`

---

## Returns

JSON string with:
- `data.listings[]` — array of vehicle listing objects
- `data.num_found` — total matching records
- `data.facets` — facet results (when `facets` param is set)
- `data.stats` — statistics (when `stats` param is set)

---

## Use Cases

### Find EVs near a ZIP code
```
search_active_cars(
  zip="90210",
  radius=25,
  powertrain_type="BEV",
  car_type="used",
  price_range="20000-45000",
  rows=10
)
```

### Discover available body types in a market
```
search_active_cars(
  state="TX",
  make="Ford",
  facets="body_type|0|50",
  rows=1
)
```

### Filter by dealership group
```
search_active_cars(
  mc_dealership_group_name="AutoNation Inc.",
  make="Toyota",
  year_range="2021-2024",
  rows=10
)
```

### Get price statistics for a model
```
search_active_cars(
  make="Honda",
  model="Accord",
  year="2023",
  stats="price,miles,dom",
  rows=1
)
```

### Search private sellers (FSBO)
```
search_active_cars(
  seller_type="fsbo",
  make="BMW",
  year_range="2020-2023",
  state="CA",
  rows=10
)
```
