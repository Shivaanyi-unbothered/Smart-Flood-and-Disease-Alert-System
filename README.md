# 🌊 Smart Flood Management and Waterborne Disease Early Warning System

**Protecting Communities. Identifying Risks. Promoting Health Awareness.**

## Project Overview

This project is a community-focused prototype intended to support flood-prone regions of Northeast India, particularly Assam and Manipur. Flooding can disrupt communities and contaminate water sources, increasing the risk of waterborne illness.

The current Python backend provides two reporting APIs:
- A flood-related community health reporting API.
- A symptom-based waterborne disease risk assessment API.

The project is intended to explore how community reports and early risk communication can support public-health awareness. It does not currently provide live flood forecasting, automated public alerts, or clinical diagnosis.

## Objectives

- Support awareness in flood-prone communities.
- Collect village-level reports about flood-related health concerns.
- Record symptoms associated with possible waterborne illness.
- Calculate preliminary risk scores from submitted reports.
- Provide API dashboard endpoints for viewing submitted reports.
- Encourage safe-water, sanitation, and preventive-health awareness.

## Features currently implemented

### 1. Flood-related reporting API (`main.py`)
- Accepts district and village information.
- Records fever and diarrhoea case counts.
- Records whether the water source is flooded.
- Calculates a preliminary risk score.
- Classifies the report as `HIGH OUTBREAK RISK` or `NORMAL`.
- Provides a dashboard endpoint.

### 2. Waterborne disease reporting API (`health_api.py`)
- Accepts district and village information.
- Records diarrhoea, fever, and stomach-cramp case counts.
- Records whether the water source is contaminated.
- Calculates a preliminary risk score.
- Returns `CRITICAL`, `WARNING`, or `NORMAL` status.
- Provides a dashboard endpoint.

### 3. Configuration (`seed_data.py`)
- Reads an optional MongoDB connection string from the `MONGODB_URI` environment variable.
- No database password or credential is included in this repository.
- MongoDB persistence is not yet connected to the reporting APIs.

## Technology Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- MongoDB configuration placeholder (database integration planned)

## Project Structure

```text
Smart-Flood-and-Disease-Alert-System/
├── main.py
├── health_api.py
├── seed_data.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Smart-Flood-and-Disease-Alert-System.git
cd Smart-Flood-and-Disease-Alert-System
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the APIs

Run the flood-related reporting API:

```bash
uvicorn main:app --reload
```

Open:
- API documentation: http://127.0.0.1:8000/docs
- Dashboard endpoint: http://127.0.0.1:8000/get-dashboard

Run the waterborne disease API in a second terminal:

```bash
uvicorn health_api:app --reload --port 8001
```

Open:
- API documentation: http://127.0.0.1:8001/docs
- Dashboard endpoint: http://127.0.0.1:8001/api/dashboard/

## Example API Requests

### Flood-related report

Send a `POST` request to `/submit-report`:

```json
{
  "district": "Kamrup",
  "village": "Example Village",
  "fever_cases": 3,
  "diarrhea_cases": 4,
  "water_source_flooded": true
}
```

### Waterborne disease health report

Send a `POST` request to `/api/health-log/`:

```json
{
  "district": "Imphal East",
  "village": "Example Village",
  "diarrhea_cases": 3,
  "fever_cases": 2,
  "stomach_cramp_cases": 2,
  "water_source_contaminated": true
}
```

Use the interactive `/docs` pages to submit test requests.

## Risk Score Notes

The current scores are simple prototype calculations based on submitted symptom counts and water-source indicators. Their thresholds are illustrative and have not been clinically or epidemiologically validated. They must not be used to diagnose disease or declare an actual outbreak.

A real deployment would require public-health expert review, validated surveillance methods, reliable data, privacy safeguards, and coordination with relevant authorities.

## Target Region

- Assam
- Manipur
- Other flood-prone communities in Northeast India

## United Nations Sustainable Development Goals

- **SDG 3 – Good Health and Well-being**
- **SDG 6 – Clean Water and Sanitation**
- **SDG 11 – Sustainable Cities and Communities**
- **SDG 13 – Climate Action**

## Future Enhancements

- Live flood and rainfall data integration.
- Interactive district- and village-level risk maps.
- SMS or mobile push notifications.
- Persistent MongoDB storage.
- Multilingual community awareness content.
- Verified health-authority alert workflows.
- Role-based dashboards for community members and health workers.
- Stronger, validated risk assessment methods.

## Project Status

**Prototype / Under Development**

The current repository contains backend APIs and preliminary risk-scoring logic. A frontend, live flood-data integration, persistent database storage, and real notification delivery are future enhancements.

## Purpose

To explore how software-based community reporting, risk awareness, and public-health information can help vulnerable communities prepare for flood-related health challenges.
