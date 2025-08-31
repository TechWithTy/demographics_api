import logging
from typing import Dict, Optional

from fastapi import APIRouter
from app.core.third_party_integrations.demographics_api.api.acs import router as acs_router

logger = logging.getLogger(__name__)
router = APIRouter()

# Aggregate sub-routers
router.include_router(acs_router)
