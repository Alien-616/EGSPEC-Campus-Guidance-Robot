"""Read-only API scaffold. No motor-control endpoints are exposed."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="EGSPEC Campus Robot API",
    version="0.1.0",
    description="Development scaffold; no live robot or LLM integration is enabled.",
)


class Destination(BaseModel):
    destination_id: str = Field(min_length=1, max_length=64)
    display_name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=500)


# Deliberately empty until destinations are surveyed and approved.
DESTINATIONS: list[Destination] = []


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mode": "scaffold", "robot_control": "disabled"}


@app.get("/api/v1/destinations", response_model=list[Destination])
def list_destinations() -> list[Destination]:
    return DESTINATIONS


@app.get("/api/v1/status")
def get_status() -> dict[str, str]:
    return {
        "system": "not_connected",
        "navigation": "not_connected",
        "motion": "disabled",
        "note": "Connect and validate robot telemetry before reporting live status.",
    }
