import os
from typing import Dict, Optional

import requests
from app.core.third_party_integrations.demographics_api import config


class CensusClient:
    """
    U.S. Census Bureau APIs.
    Docs: https://www.census.gov/data/developers/data-sets.html

    Base: https://api.census.gov/data/{year}/{dataset}
    Common datasets: ACS5, ACS1, ACS5/profile, etc.
    """

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, timeout: Optional[int] = None):
        # Prefer explicit args, then env, then config defaults
        self.api_key = api_key or os.getenv("CENSUS_API_KEY") or getattr(config, "CENSUS_API_KEY", None)
        resolved_base = base_url or os.getenv("CENSUS_API_BASE_URL") or getattr(config, "CENSUS_API_BASE_URL", "https://api.census.gov")
        # We'll append '/data' during URL build to avoid requiring it in the base
        self.base_url = (resolved_base or "https://api.census.gov").rstrip("/")
        self.timeout = int(timeout if timeout is not None else getattr(config, "CENSUS_API_TIMEOUT", 15))

    def _base(self, year: str, dataset: str) -> str:
        # Full path is {base}/data/{year}/{dataset}
        return f"{self.base_url}/data/{year}/{dataset.strip('/')}"

    def acs_get(
        self,
        *,
        year: str,
        dataset: str,
        get: str,
        for_: str,
        in_: Optional[str] = None,
        params: Optional[Dict[str, str]] = None,
    ) -> list:
        """
        GET https://api.census.gov/data/{year}/{dataset}
          ?get=NAME,B01001_001E
          &for=tract:*&in=state:06+county:075
          &key=...

        Returns parsed JSON (list of rows: header row first).
        """
        url = self._base(year, dataset)
        query: Dict[str, str] = {"get": get, "for": for_}
        if in_:
            query["in"] = in_
        if self.api_key:
            query["key"] = self.api_key
        if params:
            query.update(params)
        resp = requests.get(url, params=query, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def health(self) -> bool:
        return bool(self.api_key)