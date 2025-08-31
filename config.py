import os


CENSUS_API_BASE_URL = os.getenv("CENSUS_API_BASE_URL", "https://api.census.gov").rstrip("/")
CENSUS_API_KEY = os.getenv("CENSUS_API_KEY")
CENSUS_API_TIMEOUT = float(os.getenv("CENSUS_API_TIMEOUT", "15"))