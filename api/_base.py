import requests
from requests import Session

from app.core.third_party_integrations.demographics_api import config


class CensusAPIBase:
    """
    Lightweight base for Census API requests.
    Uses CENSUS_API_BASE_URL and CENSUS_API_TIMEOUT from config.
    """

    def __init__(self):
        self.session: Session = requests.Session()
        # Base like https://api.census.gov
        self.base_url: str = getattr(config, "CENSUS_API_BASE_URL", "https://api.census.gov").rstrip("/")
        self.timeout: int = int(getattr(config, "CENSUS_API_TIMEOUT", 15))

    def get(self, path: str, *, params: dict | None = None):
        url = f"{self.base_url}/{path.lstrip('/')}"
        resp = self.session.get(url, params=params or {}, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()