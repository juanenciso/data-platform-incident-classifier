# Data Platform Incident Classifier

A production-style API for classifying data platform incidents into structured operational categories.

This project simulates how technical incidents can be triaged using a rule-based classification layer, persistent storage, and an API-first design.

The system exposes a REST API that receives incident descriptions and returns a structured classification including category, severity, owning team, and a short explanation.

---

## Features

- FastAPI service with interactive Swagger documentation
- Rule-based incident classification engine
- Structured output for category, severity, and owning team
- SQLite persistence using SQLModel
- Incident history tracking
- Low-confidence review flag
- Statistics endpoint

---

## Example Input

```json
{
  "title": "Airflow DAG failing after deployment",
  "description": "Pipeline fails after latest release. Logs show permission denied when reading from ADLS."
}
## Example Output

{
  "id": 1,
  "title": "Airflow DAG failing after deployment",
  "description": "Pipeline fails after latest release. Logs show permission denied when reading from ADLS.",
  "category": "permissions",
  "severity": "high",
  "owning_team": "cloud-infra",
  "short_rationale": "The incident indicates an access or authorization problem.",
  "confidence": 0.92,
  "review_required": false
}

## API Endpoints

| Endpoint              | Description                     |
| --------------------- | ------------------------------- |
| GET `/health`         | Service health check            |
| POST `/classify`      | Classify a new incident         |
| GET `/incidents`      | List all stored incidents       |
| GET `/incidents/{id}` | Retrieve a specific incident    |
| GET `/stats`          | Incident statistics by category |

## Run Locally

## create virtual environment:
python3 -m venv .venv
source .venv/bin/activate

## Install dependecies:
pip install -r requirements.txt

## Run the API:
uvicorn app.main:app --reload

## Open the API docs:
http://127.0.0.1:8000/docs

## Project Structure

app/
├── api/
├── core/
├── db/
├── schemas/
├── services/
└── main.py

## Future Improvements

LLM-based classification

Hybrid rules + LLM inference

Human override endpoint

Batch classification

CSV / Excel export

Docker deployment

## Motivation

Many AI demos stop at simple predictions.
This project focuses on the system architecture around AI inference, including:

structured outputs

validation

persistence

review workflows

API-first design

This makes the project closer to a real production system.
