# Demographics API (U.S. Census)

Modular SDK and FastAPI routes to proxy Census endpoints (ACS, etc.) via our backend.

## Environment Variables

- CENSUS_API_BASE_URL (default: https://api.census.gov)
- CENSUS_API_KEY (optional)
- CENSUS_API_TIMEOUT (default: 15)

Example .env:
CENSUS_API_BASE_URL=https://api.census.gov
# Optional
CENSUS_API_KEY=your_key_here
CENSUS_API_TIMEOUT=15

## Endpoints

- GET /census/health
  - Returns: { healthy, base_url, has_api_key }

- GET /census/acs
  - Query params:
    - year (e.g., 2023)
    - dataset (e.g., acs/acs5, acs/acs1)
    - select (comma-separated variables, e.g., NAME,B01001_001E)
    - for (e.g., tract:*)
    - in (optional, e.g., state:06+county:075)
  - Proxies to: {CENSUS_API_BASE_URL}/data/{year}/{dataset}

Examples:
curl "http://localhost:8000/census/health"

curl "http://localhost:8000/census/acs?year=2023&dataset=acs/acs5&select=NAME,B01001_001E&for=tract:*&in=state:06+county:075"

## Internal Structure

- client.py: [CensusClient](cci:2://file:///c:/Users/tyriq.DESKTOP-U7P592K/OneDrive/Documents/Github-New/deal-scale-backend-autoscaling/backend/app/core/third_party_integrations/demographics_api/client.py:7:0-59:33) builds URLs as {base}/data/{year}/{dataset}, honors env/config.
- api/acs.py: Routes (`/census/health`, `/census/acs`).
- api/_base.py: [CensusAPIBase](cci:2://file:///c:/Users/tyriq.DESKTOP-U7P592K/OneDrive/Documents/Github-New/deal-scale-backend-autoscaling/backend/app/core/third_party_integrations/demographics_api/api/_base.py:6:0-22:26) with shared requests session.
- api/_requests.py: [ACSQuery](cci:2://file:///c:/Users/tyriq.DESKTOP-U7P592K/OneDrive/Documents/Github-New/deal-scale-backend-autoscaling/backend/app/core/third_party_integrations/demographics_api/api/_requests.py:5:0-10:106) model.
- api/_responses.py: `ACSResponse` alias.
- api/_enums.py, api/_exceptions.py: helpers.
- api/routes.py: Aggregates ACS sub-router without extra prefix (avoids double /census).