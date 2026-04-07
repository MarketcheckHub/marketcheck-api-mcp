# Tool: `search_uk_active_cars`

Search for cars **currently listed for sale in the UK market**.

> **Use this tool for:** Active/live UK inventory. For expired or sold UK listings from the last 90 days, use [`search_uk_recent_cars`](./search_uk_recent_cars.md).

---

## Overview

| Property | Value |
|---|---|
| Market | United Kingdom |
| Default rows | 10 (max 50) |
| API endpoint | `GET /v2/search/car/uk/active` |

---

## Critical Workflow

**Before filtering on categorical fields, always run a facets call first:**

```
# Step 1 – discover available values
search_uk_active_cars(facets="make,model,body_type,fuel_type", rows=1)

# Step 2 – use exact values returned
search_uk_active_cars(make="BMW", fuel_type="Diesel", state="England", rows=10)
```

---

## Parameters

### Location Filters

| Parameter | Type | Description |
|---|---|---|
| `latitude` | float | Latitude (-90 to 90) |
| `longitude` | float | Longitude (-180 to 180) |
| `radius` | int | Search radius in miles (max 7000) |
| `postal_code` | string | UK postal code (e.g., `"SW1A 1AA"`) |
| `zip` | string | Alias for postal_code |
| `city` | string | City name |
| `county` | string | UK county name |
| `state` | string | Region/state |
| `country` | string | Country sub-region: `"uk"`, `"england"`, `"scotland"`, `"northern ireland"`, `"wales"` |

### Vehicle Specifications

| Parameter | Type | Description |
|---|---|---|
| `make` | string | Manufacturer, comma-separated |
| `model` | string | Model name, comma-separated |
| `year` | string | Model year, comma-separated |
| `year_range` | string | Year range `"min-max"` (e.g., `"2019-2023"`) |
| `trim` | string | Trim level, comma-separated |
| `variant` | string | Variant, comma-separated |
| `model_variant` | string | Model variant filter |
| `body_type` | string | Body style, comma-separated (e.g., `"Hatchback"`, `"Saloon"`, `"Estate"`) |
| `vehicle_type` | string | Vehicle category |
| `wheelbase_category` | string | Wheelbase classification |
| `car_type` | string | `"new"` or `"used"` |
| `ymmt` | string | `Year\|Make\|Model\|Trim` combinations |
| `match` | string | Exact match fields |

### Mechanical Specifications

| Parameter | Type | Description |
|---|---|---|
| `transmission` | string | Transmission type, comma-separated |
| `doors` | int | Number of doors, comma-separated |
| `drivetrain` | string | Drivetrain, comma-separated |
| `engine` | string | Engine description, comma-separated |
| `fuel_type` | string | Fuel type (e.g., `"Petrol"`, `"Diesel"`, `"Electric"`, `"Hybrid"`) |
| `cylinders` | string | Cylinders, comma-separated |
| `engine_size` | string | Engine displacement, comma-separated |
| `engine_size_range` | string | Engine size range filter |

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
| `price_change` | string | Price change filter |
| `price_change_range` | string | Price change range |
| `is_vat_included` | bool | Filter for VAT-inclusive pricing |

### Fuel Economy & Efficiency

| Parameter | Type | Description |
|---|---|---|
| `highway_mpg_range` | string | Highway MPG range `"min-max"` |
| `city_mpg_range` | string | City MPG range `"min-max"` |
| `combined_mpg_range` | string | Combined MPG range `"min-max"` |
| `performance_co2_range` | string | CO2 emissions range |
| `ulez_compliant` | string | Filter for ULEZ (Ultra Low Emission Zone) compliant vehicles |

### UK-Specific Filters

| Parameter | Type | Description |
|---|---|---|
| `vrm` | string | Vehicle Registration Mark (number plate) |
| `vehicle_registration_mark` | string | Full vehicle registration mark |
| `vehicle_registration_date_range` | string | Registration date range `YYYYMMDD-YYYYMMDD` |
| `insurance_group` | string | UK insurance group filter |
| `num_owners` | string | Number of previous owners |
| `fca_status` | string | FCA (Financial Conduct Authority) authorization status |
| `seating_capacity` | string | Seating capacity |
| `write_off_category` | string | Insurance write-off category filter |
| `exclude_write_off_category` | string | Exclude specific write-off categories |
| `co2_emissions` | string | CO2 emissions value, comma-separated |

### Electric Vehicle Filters

| Parameter | Type | Description |
|---|---|---|
| `ev_battery_type` | string | EV battery type |
| `ev_battery_capacity_range` | string | EV battery capacity range |
| `ev_vehicle_range` | string | EV driving range filter |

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
| `first_seen_at_source_range` | string | First seen at source date range |
| `first_seen_at_mc_days` | string | First seen at MC `"max-min"` |
| `first_seen_at_mc_range` | string | First seen at MC date range |
| `last_seen_days` | string | Last seen `"max-min"` (e.g., `"3-1"`) |
| `last_seen_range` | string | Last seen date range `YYYYMMDD-YYYYMMDD` |
| `active_inventory_date_range` | string | Active within date range `YYYYMMDD-YYYYMMDD` |

### Car Location Filters

| Parameter | Type | Description |
|---|---|---|
| `car_location_seller_name` | string | Seller name at car location |
| `car_location_street` | string | Street address |
| `car_location_city` | string | City |
| `car_location_county` | string | County |
| `car_location_zip` | string | Postal code |
| `car_location_latitude` | float | Latitude coordinate |
| `car_location_longitude` | float | Longitude coordinate |

### Dealer & Source Filters

| Parameter | Type | Description |
|---|---|---|
| `dealer_id` | string | Filter by specific dealer ID |
| `dealer_type` | string | `"franchise"` or `"independent"` |
| `source` | string | Source URL, comma-separated |
| `stock_no` | string | Stock number |
| `vdp_url` | string | Vehicle detail page URL |
| `mc_website_id` | string | MarketCheck website ID |
| `mc_dealer_id` | string | MarketCheck dealer ID |
| `mc_location_id` | string | MarketCheck location ID |
| `mc_rooftop_id` | string | MarketCheck rooftop ID |
| `mc_dealership_group_id` | string | MarketCheck dealership group ID |
| `mc_dealership_group_name` | string | MarketCheck dealership group name |
| `mc_sub_dealership_group_id` | string | MarketCheck sub-dealership group ID |
| `mc_sub_dealership_group_name` | string | MarketCheck sub-dealership group name |
| `mc_category` | string | Seller category (`"dealer"` only for UK) |
| `exclude_dealer_ids` | string | Dealer IDs to exclude |
| `exclude_mc_website_ids` | string | MC website IDs to exclude |
| `exclude_sources` | string | Sources to exclude |

### Listing Filters

| Parameter | Type | Description |
|---|---|---|
| `owned` | bool | Return only dealer-owned inventory |
| `include_non_vin_listings` | bool | Include listings without VIN |
| `include_preferred_dealer_flag` | bool | Add preferred dealer flag |
| `preferred_dealers` | string | Preferred dealers filter |
| `preferred_dealers_only` | bool | Show only preferred dealers |
| `photo_links` | bool | Only listings with photos |
| `photo_links_cached` | bool | Only listings with cached photos |
| `min_photo_links` | int | Minimum number of photos |
| `min_photo_links_cached` | int | Minimum number of cached photos |
| `inventory_count_range` | string | Dealer inventory count range |
| `plot` | string | Return coordinate records for mapping |
| `uvc_id` | string | Universal Vehicle Code ID |
| `exclude_make` | string | Makes to exclude |

### Deduplication

| Parameter | Type | Description |
|---|---|---|
| `dedup` | string | Return results with `is_searchable` flag |
| `nodedup` | bool | Return without deduplication |

### Sorting & Pagination

| Parameter | Type | Default | Description |
|---|---|---|---|
| `rows` | int | `10` | Results per page (max 50) |
| `start` | int | `0` | Pagination offset |
| `sort_by` | string | — | Sort field (distance by default) |
| `sort_order` | string | `"asc"` | `"asc"` or `"desc"` |

### Response Configuration

| Parameter | Type | Description |
|---|---|---|
| `facets` | string | Field facets. Syntax: `field_name\|offset\|limit\|min_count` |
| `facet_sort` | string | `"count"` (default) or `"index"` |
| `range_facets` | string | Numeric fields for range facets |
| `stats` | string | Fields for statistics |

### MCP Server-Only Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `fetch_all_photos` | bool | `false` | When `false`, limits to 1 photo per listing |
| `include_dealer_object` | bool | `false` | Include full dealer object (includes `fca_status`, `postal_code`) |
| `include_mc_dealership_object` | bool | `false` | Include full mc_dealership object |
| `include_build_object` | bool | `false` | Include full build/specs object (includes UK-specific performance fields) |

#### UK `build` object additional fields (vs US)
`model_variant`, `variant`, `combined_mpg`, `seating_capacity`, `wheelbase_category`, `performance_torque_ftlb`, `performance_maxspeed_mph`, `performance_torque_rpm`, `performance_power_bhp`, `performance_power_rpm`, `performance_torque_nm`, `performance_power_kw`, `performance_co2`, `euro_status`

---

## Returns

JSON string with:
- `data.listings[]` — UK vehicle listings
- `data.num_found` — total matching records
- `data.facets` — facet results (when requested)
- `data.stats` — statistics (when requested)
- `region: "UK"` — included in response

---

## Use Cases

### Find electric cars in London area
```
search_uk_active_cars(
  city="London",
  radius=20,
  fuel_type="Electric",
  ulez_compliant="true",
  rows=10
)
```

### Search by VRM (number plate)
```
search_uk_active_cars(
  vrm="AB12CDE"
)
```

### Discover available body types in UK
```
search_uk_active_cars(
  facets="body_type|0|50",
  rows=1
)
```

### Filter by EV battery range
```
search_uk_active_cars(
  fuel_type="Electric",
  ev_vehicle_range="200-400",
  year_range="2021-2024",
  rows=10
)
```

### ULEZ-compliant diesel cars in England
```
search_uk_active_cars(
  country="england",
  fuel_type="Diesel",
  ulez_compliant="true",
  price_range="5000-15000",
  rows=10
)
```
