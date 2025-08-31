import logging
from typing import Optional

from fastapi import APIRouter, Query

from app.core.third_party_integrations.demographics_api.client import CensusClient

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/census", tags=["demographics_api-acs"])


# Utility

def acs_get_util(year: str, dataset: str, get: str, for_: str, in_: Optional[str]):
    client = CensusClient()
    return client.acs_get(year=year, dataset=dataset, get=get, for_=for_, in_=in_)


# Routes
@router.get("/health")
async def health() -> dict:
    client = CensusClient()
    return {
        "healthy": client.health(),
        "base_url": client.base_url,
        "has_api_key": bool(client.api_key),
    }

@router.get("/acs")
async def acs_get(year: str = Query(...), dataset: str = Query(...), get: str = Query(..., alias="select"), for_: str = Query(..., alias="for"), in_: Optional[str] = Query(None, alias="in")) -> list:
    """
    Proxy to U.S. Census ACS endpoints.
    Example: /census/acs?year=2023&dataset=acs/acs5&select=NAME,B01001_001E&for=tract:*&in=state:06+county:075
    """
    return acs_get_util(year=year, dataset=dataset, get=get, for_=for_, in_=in_)
