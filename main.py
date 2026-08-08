from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="DevAssist Incident API",
    description="A simple incident status API for the DevAssist AI agent.",
    version="1.0.0",
)

INCIDENTS = {
    "101": {
        "incident_id": "101",
        "service": "Authentication API",
        "status": "Investigating",
        "severity": "High",
        "impact": "Users are experiencing login failures.",
    },
    "102": {
        "incident_id": "102",
        "service": "Payment API",
        "status": "Resolved",
        "severity": "Medium",
        "impact": "Payment requests were intermittently failing.",
    },
    "103": {
        "incident_id": "103",
        "service": "User Profile API",
        "status": "Monitoring",
        "severity": "Low",
        "impact": "Some users experienced delayed profile updates.",
    },
}


@app.get("/")
def root():
    return {"message": "DevAssist Incident API is running"}


@app.get("/incidents/{incident_id}")
def get_incident_status(incident_id: str):
    incident = INCIDENTS.get(incident_id)

    if not incident:
        raise HTTPException(
            status_code=404,
            detail=f"Incident {incident_id} was not found.",
        )

    return incident