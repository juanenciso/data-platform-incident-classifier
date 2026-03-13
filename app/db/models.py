from typing import Optional
from sqlmodel import SQLModel, Field


class IncidentRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    category: str
    severity: str
    owning_team: str
    short_rationale: str
    confidence: float
