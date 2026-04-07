# Tool: `get_car_history`

Retrieve the **online listing history** for a vehicle identified by its VIN.

---

## Overview

| Property | Value |
|---|---|
| Market | US, Canada |
| Required | VIN (17 characters) |
| API endpoint | `GET /v2/history/car/{vin}` |
| Default sort | Descending by listing date / last seen date |

---

## Parameters

| Parameter | Type | Default | Required | Description |
|---|---|---|---|---|
| `vin` | string | — | **Yes** | 17-character Vehicle Identification Number |
| `fields` | string | — | No | Comma-separated list of specific fields to return (reduces response size) |
| `page` | int | `1` | No | Pagination — page number to fetch |
| `sort_order` | string | `"asc"` | No | Sort order: `"asc"` or `"desc"` |

---

## Returns

JSON string with an array of historical listing records, each containing:
- Listing ID, price, mileage
- Listing dates (first seen, last seen)
- Dealer name and location
- Days on market for that specific listing
- VDP (vehicle detail page) URL

---

## Key Insights from History

| Analysis | How |
|---|---|
| Price history | Compare `price` across listing records |
| How long on market | Review `dom` (days on market) per listing |
| Dealer history | Track which dealers have listed the vehicle |
| Listing ID changes | Each price/mileage change creates a new listing ID |
| Current vs. past | Returns all listing records for a VIN — both active and expired |

---

## Use Cases

### Get full listing history for a VIN
```
get_car_history(
  vin="1HGCV1F34JA123456"
)
```

### Get history sorted oldest first
```
get_car_history(
  vin="1HGCV1F34JA123456",
  sort_order="asc"
)
```

### Fetch specific fields only
```
get_car_history(
  vin="1HGCV1F34JA123456",
  fields="id,price,miles,dom,first_seen_at,last_seen_at,dealer.name"
)
```

### Paginate through large history
```
get_car_history(
  vin="1HGCV1F34JA123456",
  page=2
)
```

---

## Common Workflow

For vehicle valuation research:
1. **Decode specs** → `decode_vin_neovin(vin=...)`
2. **Check price history** → `get_car_history(vin=...)` to see how price has changed
3. **Get current market price** → `predict_price_with_comparables(vin=..., miles=...)`
