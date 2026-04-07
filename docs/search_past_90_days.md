# Tool: `search_past_90_days`

Search **expired and sold** car listings from the **last 90 days** in the US and Canada markets.

> **This endpoint returns ONLY expired/sold listings — NOT active inventory.** For currently active listings, use [`search_active_cars`](./search_active_cars.md).

---

## Overview

| Property | Value |
|---|---|
| Markets | US, Canada |
| Data | Expired/sold listings from last 90 days |
| Seller types | `dealer` only |
| Default rows | 5 (max 50) |
| API endpoint | `GET /v2/search/car/recents` |
| Billing | Higher rate than active search |

---

## Important Distinctions

### VIN vs Listing ID
- A single VIN can have **multiple listing IDs** (each price/mileage change creates a new listing ID)
- When `expired=false`: shows listings for VINs that are currently active in the market, but the specific listing record is expired. The current/latest listing is in the active search API.
- This endpoint is for **historical market analysis**, not current inventory.

### Location Requirement
At least **one** location filter is **required**:
- `city`, `state`, `zip`, `dealer_id`, `source`, or `latitude + longitude + radius`
- For geo queries: `radius` cannot exceed **100 miles**

### Limitations vs Active Search
- Does **not** accept `facets`, `stats`, and `range_facets` in a single call — use separate calls
- Charged at higher rates

---

## Key Use Cases
- Historical pricing trends and sold vehicle analysis
- Days on market analysis for expired listings
- Dealer inventory turnover patterns
- Market intelligence from recently transacted inventory
- Average market prices from recent sales

---

## Parameters

### Location Filters *(at least one required)*

| Parameter | Type | Description |
|---|---|---|
| `city` | string | City name |
| `state` | string | 2-letter state code |
| `zip` | string | ZIP code |
| `latitude` | float | Latitude coordinate |
| `longitude` | float | Longitude coordinate |
| `radius` | int | Search radius in miles (**max 100**) |
| `country` | string | Country code |
| `msa_code` | string | Metropolitan Statistical Area code |

### Special Status Filters

| Parameter | Type | Description |
|---|---|---|
| `sold` | bool | Fetch only sold/expired listings |
| `expired` | bool | `true` = expired only, `false` = listings for VINs still active elsewhere |

### Vehicle Specifications

| Parameter | Type | Description |
|---|---|---|
| `make` | string | Manufacturer |
| `model` | string | Model name |
| `year` | int | Model year |
| `year_range` | string | Year range `"min-max"` |
| `trim` | string | Trim level |
| `version` | string | Version/variant |
| `car_type` | string | `"new"`, `"used"`, or `"certified"` |
| `body_type` | string | Body style — use facets to validate |
| `body_subtype` | string | Body subtype |
| `vehicle_type` | string | Vehicle category |
| `fuel_type` | string | Fuel type — use facets to discover values first |
| `drivetrain` | string | Drivetrain |
| `transmission` | string | Transmission type |
| `engine` | string | Engine description |
| `engine_size` | string | Engine displacement |
| `engine_size_range` | string | Engine size range `"min-max"` |
| `engine_aspiration` | string | Engine aspiration |
| `engine_block` | string | Engine block type |
| `cylinders` | int | Number of cylinders |
| `doors` | int | Number of doors |
| `seating_capacity` | int | Number of seats |

### Color Filters

| Parameter | Type | Description |
|---|---|---|
| `exterior_color` | string | Exterior color, comma-separated |
| `interior_color` | string | Interior color, comma-separated |
| `base_exterior_color` | string | Normalized base exterior color |
| `base_interior_color` | string | Normalized base interior color |
| `base_ext_color` | string | Alias for `base_exterior_color` |
| `base_int_color` | string | Alias for `base_interior_color` |

### Price & Mileage Filters

| Parameter | Type | Description |
|---|---|---|
| `price_range` | string | Price range `"min-max"` |
| `msrp_range` | string | MSRP range `"min-max"` |
| `miles_range` | string | Mileage range `"min-max"` |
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
| `first_seen_days` | string | First seen `"max-min"` (e.g., `"30-10"`) |
| `first_seen_range` | string | First seen date range `YYYYMMDD-YYYYMMDD` |
| `first_seen_at_source_days` | string | First seen at source `"max-min"` |
| `first_seen_at_source_range` | string | First seen at source date range `YYYYMMDD-YYYYMMDD` |
| `first_seen_at_mc_days` | string | First seen at MC `"max-min"` |
| `first_seen_at_mc_range` | string | First seen at MC date range `YYYYMMDD-YYYYMMDD` |
| `last_seen_days` | string | Last seen `"max-min"` (e.g., `"3-1"`) |
| `last_seen_range` | string | Last seen date range `YYYYMMDD-YYYYMMDD` |
| `active_inventory_date_range` | string | Active within date range `YYYYMMDD-YYYYMMDD` |

### Vehicle Identification

| Parameter | Type | Description |
|---|---|---|
| `vin` | string | Single 17-character VIN |
| `vins` | string | Comma-separated VINs (max 10) |
| `taxonomy_vins` | string | Comma-separated 10-character taxonomy VINs |
| `ymmt` | string | `Year\|Make\|Model\|Trim` combinations |
| `match` | string | Exact match on fields |

### Carfax Filters

| Parameter | Type | Description |
|---|---|---|
| `carfax_1_owner` | string | One-owner filter |
| `carfax_clean_title` | string | Clean title filter |

### Finance & Lease Filters

| Parameter | Type | Description |
|---|---|---|
| `include_finance` | bool | Include only listings with finance options |
| `include_lease` | bool | Include only listings with lease options |
| `finance_loan_apr` | string | Finance APR filter |
| `finance_loan_term` | string | Finance loan term |
| `finance_emp` | string | Finance estimated monthly payment |
| `finance_down_payment` | string | Finance down payment |
| `finance_down_payment_per` | string | Finance down payment percentage |
| `lease_term` | string | Lease term |
| `lease_emp` | string | Lease estimated monthly payment |
| `lease_down_payment` | string | Lease down payment |

### Dealer & Source Filters

| Parameter | Type | Description |
|---|---|---|
| `dealer_id` | string | Filter by specific dealer ID |
| `dealer_name` | string | Filter by dealer name |
| `dealer_type` | string | `"franchise"` or `"independent"` |
| `dealership_group_name` | string | Filter by dealership group name |
| `source` | string | Filter by source URL |
| `stock_no` | string | Filter by stock number |
| `vdp_url` | string | Filter by vehicle detail page URL |
| `mc_category` | string | Seller type — only `"dealer"` supported for recent search |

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
| `dedup` | bool | Return results with `is_searchable` flag |
| `nodedup` | bool | Return results without deduplication |
| `exclude_certified` | bool | Exclude certified vehicles |
| `exclude_make` | string | Makes to exclude |
| `exclude_dealer_ids` | string | Dealer IDs to exclude |
| `exclude_mc_website_ids` | string | MC website IDs to exclude |
| `exclude_sources` | string | Sources to exclude |

### Listing Filters

| Parameter | Type | Description |
|---|---|---|
| `owned` | bool | Return only dealer-owned inventory |
| `in_transit` | bool | In-transit vehicles only |
| `include_non_vin_listings` | bool | Include listings without VIN |
| `include_relevant_links` | bool | Include relevant links |
| `photo_links` | bool | Only listings with photos |
| `photo_links_cached` | bool | Only listings with cached photos |
| `plot` | bool | Return coordinate records for mapping |

### Sorting & Pagination

| Parameter | Type | Default | Description |
|---|---|---|---|
| `rows` | int | `5` | Results per page (max 50) |
| `start` | int | `0` | Pagination offset |
| `sort_by` | string | — | Sort field: `dist`, `price`, `miles`, `msrp`, `dom`, `last_seen`, `first_seen`, etc. |
| `sort_order` | string | `"asc"` | `"asc"` or `"desc"` |

### Response Configuration

> **Note:** Do not combine `facets`, `stats`, and `range_facets` in a single call — make separate requests.

| Parameter | Type | Description |
|---|---|---|
| `facets` | string | Single field facet. Syntax: `field_name\|offset\|limit\|min_count` |
| `facet_sort` | string | `"count"` (default) or `"index"` |
| `range_facets` | string | Single numeric field for range facets |
| `stats` | string | Single field for statistics |

### MCP Server-Only Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `fetch_all_photos` | bool | `false` | When `false`, limits to 1 photo per listing |
| `include_dealer_object` | bool | `false` | Include full dealer object |
| `include_mc_dealership_object` | bool | `false` | Include full mc_dealership object |
| `include_build_object` | bool | `false` | Include full build/specs object |

---

## Returns

JSON string with:
- `data.listings[]` — array of historical listing objects
- `data.num_found` — total matching records
- `data.facets` — facet results (when requested separately)

---

## Use Cases

### Analyze recently sold Toyotas in Texas
```
search_past_90_days(
  state="TX",
  make="Toyota",
  sold=true,
  price_range="25000-60000",
  rows=10
)
```

### Get average days on market for a dealer
```
search_past_90_days(
  dealer_id="123456",
  stats="dom",
  rows=1
)
```

### Price trend analysis by city
```
search_past_90_days(
  city="Chicago",
  state="IL",
  make="Honda",
  model="CR-V",
  year_range="2021-2023",
  rows=10,
  sort_by="last_seen",
  sort_order="desc"
)
```

### Find expired listings for a specific VIN
```
search_past_90_days(
  vin="1HGCV1F34JA123456",
  state="CA"
)
```
