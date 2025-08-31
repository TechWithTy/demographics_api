from typing import Optional

from pydantic import BaseModel, Field


class ACSQuery(BaseModel):
    year: str = Field(..., description="Census year, e.g., 2023")
    dataset: str = Field(..., description="Dataset, e.g., acs/acs5 or acs/acs1")
    select: str = Field(..., description="Comma-separated variables, e.g., NAME,B01001_001E")
    for_: str = Field(..., alias="for", description="Geo 'for' clause, e.g., tract:*")
    in_: Optional[str] = Field(None, alias="in", description="Geo 'in' clause, e.g., state:06+county:075")