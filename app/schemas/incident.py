from pydantic import BaseModel, Field


class IncidentCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=200)
    description: str = Field(..., min_length=10, max_length=2000)


class ClassificationResult(BaseModel):
    category: str
    severity: str
    owning_team: str
    short_rationale: str
    confidence: float


class IncidentResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    severity: str
    owning_team: str
    short_rationale: str
    confidence: float
    review_required: bool
