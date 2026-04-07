# Tool: `decode_vin_neovin`

Decode a Vehicle Identification Number (VIN) to retrieve **comprehensive vehicle specifications** using the NeoVIN decoder.

---

## Overview

| Property | Value |
|---|---|
| Required | VIN (17 characters) |
| API endpoint | `GET /v2/decode/car/neovin/{vin}/specs` |
| Data quality | Better than standard VIN decoders — includes trim, options, pricing |

---

## Parameters

| Parameter | Type | Default | Required | Description |
|---|---|---|---|---|
| `vin` | string | — | **Yes** | 17-character Vehicle Identification Number |
| `include_generic` | bool | `false` | No | Include generic vehicle data in the response |

---

## Returns

JSON string with detailed vehicle specifications including:

| Category | Fields |
|---|---|
| **Identity** | Year, make, model, trim, version |
| **Engine** | Engine type, displacement, cylinders, block, aspiration, horsepower, torque |
| **Transmission** | Type, speeds |
| **Drivetrain** | AWD, FWD, RWD, 4WD |
| **Dimensions** | Overall height, length, width, wheelbase |
| **Weight** | Curb weight, GVWR |
| **Fuel Economy** | City MPG, highway MPG, combined MPG |
| **Pricing** | Base MSRP, destination charge |
| **Installed Options** | Factory-installed packages and features |
| **Available Options** | Optional packages and features offered for the trim |
| **Interior/Exterior** | Standard and available colors |
| **Seating** | Standard seating capacity |
| **Confidence** | Data confidence ratings for decoded fields |
| **Powertrain** | Powertrain classification (BEV, HEV, PHEV, etc.) |

---

## Use Cases

### Decode a VIN for full specifications
```
decode_vin_neovin(
  vin="1HGCV1F34JA123456"
)
```

### Include generic data
```
decode_vin_neovin(
  vin="1HGCV1F34JA123456",
  include_generic=true
)
```

---

## Common Workflow

Use NeoVIN decoding as the **first step** in vehicle research:

1. **Decode VIN** → `decode_vin_neovin(vin=...)` — confirm all specs, trim, options
2. **Predict price** → `predict_price_with_comparables(vin=..., miles=...)`
3. **Check history** → `get_car_history(vin=...)` for past listing data
4. **Find comparables** → `search_active_cars(make=..., model=..., trim=..., year=...)` using exact spec values from the decode
