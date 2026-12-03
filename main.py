"""
Smart Flood Management and Waterborne Disease Early Warning System
Flood-related community reporting API.

Run:
    uvicorn main:app --reload
API docs:
    http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="Smart Flood Management and Disease Alert System",
    description="Prototype API for community flood-related health reporting and risk assessment.",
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


class ReportSchema(BaseModel):
    district: str = Field(..., min_length=1)
    village: str = Field(..., min_length=1)
    fever_cases: int = Field(..., ge=0)
    diarrhea_cases: int = Field(..., ge=0)
    water_source_flooded: bool


@app.get("/")
def home():
    return {
        "message": "Smart Flood and Disease Alert System API is running",
        "documentation": "/docs",
    }


@app.post("/submit-report")
def submit_report(data: ReportSchema):
    # Preliminary prototype score; not a clinically validated prediction.
    risk_score = (data.fever_cases * 1.5) + (data.diarrhea_cases * 2.0)
    if data.water_source_flooded:
        risk_score += 5.0

    risk_level = "HIGH OUTBREAK RISK" if risk_score >= 8.0 else "NORMAL"

    report_entry = {
        "id": len(database_reports) + 1,
        "district": data.district,
        "village": data.village,
        "fever_cases": data.fever_cases,
        "diarrhea_cases": data.diarrhea_cases,
        "water_source_flooded": data.water_source_flooded,
        "risk_score": risk_score,
        "risk_level": risk_level,
    }
    database_reports.append(report_entry)
    return {"message": "Report submitted successfully!", "data": report_entry}


@app.get("/get-dashboard")
def get_dashboard():
    return {
        "total_reports": len(database_reports),
        "reports": database_reports,
    }
