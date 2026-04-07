# Tool: `predict_price_with_comparables`

Predict the market price for a vehicle by VIN, along with a set of **comparable active listings** for market positioning context.

---

## Overview

| Property | Value |
|---|---|
| Market | US |
| Required | VIN (17 characters) |
| API endpoint | `GET /v2/predict/car/us/marketcheck_price/comparables` |

---

## Parameters

| Parameter | Type | Default | Required | Description |
|---|---|---|---|---|
| `vin` | string | — | **Yes** | 17-character Vehicle Identification Number |
| `miles` | int | `50000` | No | Total miles driven on the vehicle |
| `dealer_type` | string | `"franchise"` | No | Dealer type: `"franchise"` or `"independent"` |
| `zip` | string | `"50501"` | No | ZIP code for location-based pricing (default: Des Moines, IA) |
| `city` | string | — | No | City name — if provided with `state`, takes precedence over `zip` |
| `state` | string | — | No | 2-letter state code — required when using `city` instead of `zip` |
| `is_certified` | bool | `false` | No | Whether the vehicle is certified pre-owned |

### Location Logic
- If both `city` and `state` are provided, they take precedence over `zip`
- If only `zip` is provided (or neither), `zip` is used (default: `50501`)
- Location affects comparable pricing in the market

---

## Returns

JSON string containing:
- **Predicted price** — MarketCheck estimated market value
- **MSRP** — Manufacturer's Suggested Retail Price
- **Comparable listings** — Active vehicles in the market matching the VIN's specs
  - Price, mileage, dealer info, location for each comparable

---

## Use Cases

### Basic price prediction
```
predict_price_with_comparables(
  vin="1HGCV1F34JA123456"
)
```

### Location-specific valuation
```
predict_price_with_comparables(
  vin="1HGCV1F34JA123456",
  miles=35000,
  zip="90210",
  dealer_type="franchise"
)
```

### Certified pre-owned valuation
```
predict_price_with_comparables(
  vin="1HGCV1F34JA123456",
  miles=28000,
  is_certified=true,
  city="Los Angeles",
  state="CA"
)
```

### Independent dealer valuation
```
predict_price_with_comparables(
  vin="1HGCV1F34JA123456",
  miles=65000,
  dealer_type="independent",
  zip="77001"
)
```

---

## Common Workflow

For a comprehensive vehicle valuation:
1. **Decode the VIN** → `decode_vin_neovin(vin=...)` to confirm vehicle specs
2. **Predict price** → `predict_price_with_comparables(vin=..., miles=..., zip=...)` for market value and comparables
3. **Check history** → `get_car_history(vin=...)` to understand past listing prices
