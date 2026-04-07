# Tool: `search_uk_recent_cars`

Search for **expired and sold** car listings from the **last 90 days** in the UK market.

> **This endpoint returns ONLY expired/sold listings — NOT active inventory.** For currently active UK listings, use [`search_uk_active_cars`](./search_uk_active_cars.md).

---

## Overview

| Property | Value |
|---|---|
| Market | United Kingdom |
| Data | Expired/sold listings from last 90 days |
| API endpoint | `GET /v2/search/car/uk/recents` |

---

## Parameters

### Location Filters

| Parameter | Type | Description |
|---|---|---|
| `latitude` | float | Latitude (-90 to 90) |
| `longitude` | float | Longitude (-180 to 180) |
| `radius` | int | Search radius in miles (max 100 for recent search) |
| `zip` | string | ZIP/postal code |
| `postal_code` | string | UK postal code |
| `city` | string | City name |
| `county` | string | UK county |
| `state` | string | Region/state |

### Special Status Filters

| Parameter | Type | Description |
|---|---|---|
| `sold` | bool | Fetch only sold listings |
| `expired` | bool | `true` = expired only, `false` = listings for still-active VINs |

### Financial Options

| Parameter | Type | Description |
|---|---|---|
| `car_include_lease` | bool | Include listings with leasing options |
| `car_include_finance` | bool | Include listings with finance options |
| `lease_term` | int | Lease term filter |
| `lease_down_payment` | int | Lease down payment filter |
| `lease_emp` | int | Lease estimated monthly payment |
| `finance_loan_term` | int | Finance loan term |
| `finance_loan_apr` | float | Finance APR |
| `finance_emp` | int | Finance estimated monthly payment |
| `finance_down_payment` | int | Finance down payment |
| `finance_down_payment_per` | float | Finance down payment percentage |

### Vehicle Specifications

| Parameter | Type | Description |
|---|---|---|
| `make` | string | Manufacturer, comma-separated |
| `model` | string | Model name, comma-separated |
| `year` | string | Model year, comma-separated |
| `year_range` | string | Year range `"min-max"` |
| `trim` | string | Trim level, comma-separated |
| `variant` | string | Variant, comma-separated |
| `model_variant` | string | Model variant |
| `body_type` | string | Body style, comma-separated |
| `body_subtype` | string | Body subtype |
| `vehicle_type` | string | Vehicle category |
| `wheelbase_category` | string | Wheelbase classification |
| `car_type` | string | `"new"`, `"used"`, or `"certified"` |
| `ymmt` | string | `Year\|Make\|Model\|Trim` combinations |
| `match` | string | Exact match fields |

### Mechanical Specifications

| Parameter | Type | Description |
|---|---|---|
| `cylinders` | int | Number of cylinders |
| `transmission` | string | Transmission type |
| `doors` | int | Number of doors |
| `drivetrain` | string | Drivetrain |
| `engine` | string | Engine description |
| `engine_size` | string | Engine displacement |
| `engine_size_range` | string | Engine size range |
| `engine_aspiration` | string | Engine aspiration |
| `engine_block` | string | Engine block type |
| `fuel_type` | string | Fuel type |

### Color Filters

| Parameter | Type | Description |
|---|---|---|
| `exterior_color` | string | Exterior color, comma-separated |
| `interior_color` | string | Interior color, comma-separated |
| `base_exterior_color` | string | Normalized base exterior color |
| `base_interior_color` | string | Normalized base interior color |
| `base_ext_color` | string | Alias for `base_exterior_color` |
| `base_int_color` | string | Alias for `base_interior_color` |

### Price & Mileage

| Parameter | Type | Description |
|---|---|---|
| `price_range` | string | Price range `"min-max"` (in GBP) |
| `msrp_range` | string | MSRP range `"min-max"` |
| `miles_range` | string | Mileage range `"min-max"` |
| `price_change_range` | string | Price change range |
| `is_vat_included` | bool | VAT-inclusive pricing filter |

### Fuel Economy & Efficiency

| Parameter | Type | Description |
|---|---|---|
| `highway_mpg_range` | string | Highway MPG range `"min-max"` |
| `city_mpg_range` | string | City MPG range `"min-max"` |
| `combined_mpg_range` | string | Combined MPG range `"min-max"` |
| `ulez_compliant` | string | ULEZ compliant filter |

### Market Timing Filters

| Parameter | Type | Description |
|---|---|---|
| `dom_range` | string | Days on Market range `"min-max"` |
| `dom_active_range` | string | Active Days on Market range `"min-max"` |
| `dom_180_range` | string | Last 180 Days on Market range `"min-max"` |
| `dos_active_range` | string | Active Days on Site range `"min-max"` |
| `first_seen_days` | string | First seen `"max-min"` |
| `first_seen_range` | string | First seen date range `YYYYMMDD-YYYYMMDD` |
| `first_seen_at_source_days` | string | First seen at source `"max-min"` |
| `first_seen_at_source_range` | string | First seen at source date range |
| `first_seen_at_mc_days` | string | First seen at MC `"max-min"` |
| `first_seen_at_mc_range` | string | First seen at MC date range |
| `last_seen_days` | string | Last seen `"max-min"` |
| `last_seen_range` | string | Last seen date range `YYYYMMDD-YYYYMMDD` |
| `active_inventory_date_range` | string | Active within date range `YYYYMMDD-YYYYMMDD` |

### UK-Specific Filters

| Parameter | Type | Description |
|---|---|---|
| `vrm` | string | Vehicle Registration Mark |
| `insurance_group` | string | UK insurance group |
| `num_owners` | string | Number of previous owners |
| `write_off_category` | string | Insurance write-off category |
| `exclude_write_off_category` | string | Exclude specific write-off categories |
| `fca_status` | string | FCA authorization status |
| `seating_capacity` | string | Seating capacity |

### Dealer & Source Filters

| Parameter | Type | Description |
|---|---|---|
| `dealer_id` | string | Filter by specific dealer ID |
| `dealer_name` | string | Filter by dealer name |
| `dealer_type` | string | `"franchise"` or `"independent"` |
| `dealership_group_name` | string | Dealership group name |
| `source` | string | Source URL |
| `exclude_dealer_ids` | string | Dealer IDs to exclude |
| `exclude_mc_website_ids` | string | MC website IDs to exclude |
| `exclude_sources` | string | Sources to exclude |
| `mc_website_id` | string | MarketCheck website ID |
| `mc_dealer_id` | string | MarketCheck dealer ID |
| `mc_location_id` | string | MarketCheck location ID |
| `mc_rooftop_id` | string | MarketCheck rooftop ID |
| `mc_dealership_group_id` | string | MarketCheck dealership group ID |
| `mc_dealership_group_name` | string | MarketCheck dealership group name |
| `mc_sub_dealership_group_id` | string | MarketCheck sub-dealership group ID |
| `mc_sub_dealership_group_name` | string | MarketCheck sub-dealership group name |
| `mc_category` | string | Seller category |

### Advanced Filters

| Parameter | Type | Description |
|---|---|---|
| `country` | string | Sub-region: `"uk"`, `"england"`, `"scotland"`, `"northern ireland"`, `"wales"` |
| `owned` | bool | Return only dealer-owned inventory |
| `exclude_certified` | bool | Exclude certified vehicles |
| `include_non_vin_listings` | bool | Include listings without VIN |
| `include_relevant_links` | bool | Include relevant links |
| `photo_links` | bool | Only listings with photos |
| `photo_links_cached` | bool | Only listings with cached photos |
| `stock_no` | string | Stock number |
| `vdp_url` | string | Vehicle detail page URL |
| `plot` | string | Return coordinate records for mapping |
| `nodedup` | bool | Return without deduplication |
| `dedup` | string | Return with `is_searchable` flag |
| `exclude_make` | string | Makes to exclude |

### Sorting & Pagination

| Parameter | Type | Default | Description |
|---|---|---|---|
| `rows` | int | `10` | Results per page (max 50) |
| `start` | int | `0` | Pagination offset |
| `sort_by` | string | — | Sort field |
| `sort_order` | string | `"asc"` | `"asc"` or `"desc"` |

### Response Configuration

| Parameter | Type | Description |
|---|---|---|
| `facets` | string | Field facets. Syntax: `field_name\|offset\|limit\|min_count` |
| `facet_sort` | string | `"count"` or `"index"` |
| `range_facets` | string | Numeric fields for range facets |
| `stats` | string | Fields for statistics |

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
- `data.listings[]` — array of expired/sold UK listing records
- `data.num_found` — total matching records

---

## Use Cases

### Analyze recently sold EVs in London
```
search_uk_recent_cars(
  city="London",
  radius=25,
  fuel_type="Electric",
  sold=true,
  rows=10
)
```

### UK dealer inventory turnover analysis
```
search_uk_recent_cars(
  dealer_id="123456",
  stats="dom",
  rows=1
)
```

### Price trend for used BMWs in England
```
search_uk_recent_cars(
  country="england",
  make="BMW",
  car_type="used",
  year_range="2020-2023",
  price_range="15000-40000",
  rows=10,
  sort_by="last_seen",
  sort_order="desc"
)
```
