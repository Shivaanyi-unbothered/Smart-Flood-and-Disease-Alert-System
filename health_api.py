"""
Waterborne Disease Early Warning API.

Run separately from main.py:
    uvicorn health_api:app --reload --port 8001
API docs:
    http://127.0.0.1:8001/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="Waterborne Disease Early Warning API",
    description="Prototype symptom-reporting and risk assessment API.",
    version="1.0.0",
)

# Development setting. Restrict allowed origins before production deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Prototype-only storage. Reports are lost when the server restarts.
database_reports = []


class SymptomReport(BaseModel):
    district: str = Field(..., min_length=1)
    village: str = Field(..., min_length=1)
    diarrhea_cases: int = Field(..., ge=0)
    fever_cases: int = Field(..., ge=0)
    stomach_cramp_cases: int = Field(..., ge=0)
    water_source_contaminated: bool


@app.get("/")
def home():
    return {
        "message": "Waterborne Disease Early Warning API is running",
        "documentation": "/docs",
    }


@app.post("/api/health-log/")
def submit_health_log(data: SymptomReport):
    # Preliminary prototype score; not a clinical diagnosis or validated forecast.
    risk_score = (
        data.diarrhea_cases * 2.5
        + data.stomach_cramp_cases * 1.5
        + data.fever_cases * 1.0
    )

    if data.water_source_contaminated:
        risk_score += 5.0

    if risk_score >= 10.0:
        alert_status = "CRITICAL: Outbreak Imminent"
    elif risk_score >= 5.0:
        alert_status = "WARNING: Monitor Village Closely"
    else:
        alert_status = "NORMAL: Safe"

    report_entry = {
        "id": len(database_reports) + 1,
        "district": data.district,
        "village": data.village,
        "diarrhea_cases": data.diarrhea_cases,
        "fever_cases": data.fever_cases,
        "stomach_cramp_cases": data.stomach_cramp_cases,
        "water_source_contaminated": data.water_source_contaminated,
        "calculated_risk_score": risk_score,
        "alert_status": alert_status,
    }

    database_reports.append(report_entry)
    return {"message": "Health data logged successfully!", "data": report_entry}


@app.get("/api/dashboard/")
def get_dashboard():
    return {
        "total_logs": len(database_reports),
        "reports": database_reports,
    }
