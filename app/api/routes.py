from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.db.models import IncidentRecord
from app.db.session import get_session
from app.schemas.incident import IncidentCreate, IncidentResponse
from app.services.classifier import classify_incident

router = APIRouter()


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/classify", response_model=IncidentResponse)
def classify_and_store(
    incident: IncidentCreate,
    session: Session = Depends(get_session),
):
    result = classify_incident(incident.title, incident.description)

    record = IncidentRecord(
        title=incident.title,
        description=incident.description,
        category=result.category,
        severity=result.severity,
        owning_team=result.owning_team,
        short_rationale=result.short_rationale,
        confidence=result.confidence,
    )

    session.add(record)
    session.commit()
    session.refresh(record)

    return IncidentResponse(
        id=record.id,
        title=record.title,
        description=record.description,
        category=record.category,
        severity=record.severity,
        owning_team=record.owning_team,
        short_rationale=record.short_rationale,
        confidence=record.confidence,
        review_required=result.confidence < 0.7,
    )


@router.get("/incidents/{incident_id}", response_model=IncidentResponse)
def get_incident(
    incident_id: int,
    session: Session = Depends(get_session),
):
    record = session.get(IncidentRecord, incident_id)

    if not record:
        raise HTTPException(status_code=404, detail="Incident not found")

    return IncidentResponse(
        id=record.id,
        title=record.title,
        description=record.description,
        category=record.category,
        severity=record.severity,
        owning_team=record.owning_team,
        short_rationale=record.short_rationale,
        confidence=record.confidence,
        review_required=record.confidence < 0.7,
    )


@router.get("/incidents")
def list_incidents(session: Session = Depends(get_session)):
    statement = select(IncidentRecord)
    records = session.exec(statement).all()
    return records


@router.get("/stats")
def incident_stats(session: Session = Depends(get_session)):
    statement = select(IncidentRecord)
    incidents = session.exec(statement).all()

    total = len(incidents)
    by_category = {}

    for incident in incidents:
        by_category[incident.category] = by_category.get(incident.category, 0) + 1

    return {
        "total_incidents": total,
        "by_category": by_category,
    }
