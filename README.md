# Fleet Management System

A custom Fleet Management application built using the Frappe Framework.

## Features

- Vehicle management
- Driver management
- Trip management
- Vehicle and Driver relationships through Link fields
- Unique vehicle registration numbers
- Unique driving license numbers
- Driver license expiry validation
- Vehicle availability validation
- Prevention of overlapping vehicle assignments
- Prevention of overlapping driver assignments
- Vehicle trip history custom button
- REST API support

## DocTypes

### Vehicle
Stores vehicle information, registration number, type, capacity and status.

### Driver
Stores driver details, contact number, license number, expiry date and status.

### Trip
Stores journey details and links each trip to one Vehicle and one Driver.

## Relationships

- Vehicle → Trip (one-to-many over time)
- Driver → Trip (one-to-many over time)
- Trip → Vehicle (Link)
- Trip → Driver (Link)

## Backend Logic

The Trip controller validates:
- Start and end dates
- Driver active status
- Driver license expiry
- Vehicle operational status
- Overlapping trips for vehicles
- Overlapping trips for drivers

## Custom API

**Get vehicle trip history**

`GET /api/method/fleet_management.fleet_management.doctype.trip.trip.get_vehicle_trip_summary?vehicle=VEHICLE_RECORD_NAME`

## REST API

| Operation | Method | Endpoint |
|---|---|---|
| List vehicles | GET | `/api/resource/Vehicle` |
| Create vehicle | POST | `/api/resource/Vehicle` |
| Read vehicle | GET | `/api/resource/Vehicle/{name}` |
| Update vehicle | PUT | `/api/resource/Vehicle/{name}` |
| Delete vehicle | DELETE | `/api/resource/Vehicle/{name}` |
| List drivers | GET | `/api/resource/Driver` |
| List trips | GET | `/api/resource/Trip` |

The same standard resource endpoints support CRUD for Driver and Trip.

## Authentication

Use Frappe API key and secret token authentication.

`Authorization: token API_KEY:API_SECRET`

Never commit actual credentials to the repository.

## Installation

```bash
bench get-app https://github.com/YOUR_USERNAME/fleet_management.git
bench --site your-site.localhost install-app fleet_management
```

## Screenshots and Demo

See the `docs/screenshots/` directory for application screenshots.

Demo video: Add your demo video link here.

## Technology Stack

- Frappe Framework v15
- Python
- JavaScript
- MariaDB
- REST API
