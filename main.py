from pathlib import Path
from fastapi import FastAPI, HTTPException
from jobfeed.feed import load, search

app = FastAPI(
    title="Job Feed API",
    description="Search jobs by city, role and fresher eligibility.",
    version="1.0.0"
)

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

# API information
@app.get("/")
def home():
    return {
        "message": "Job Feed Search API",
        "status": "running",
        "version": "1.0.0",
        "endpoints": {
            "jobs": "/jobs",
            "search": "/jobs?city=Pune&q=analyst",
            "documentation": "/docs"
        }
    }

# Search and filter job records
@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    """Return filtered jobs sorted by latest posting date."""
    try:
        jobs = load(DATA_PATH)
        return search(
            jobs,
            city=city,
            role_contains=q,
            fresher_only=fresher_only
        )
    except (OSError, ValueError) as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to load job data."
        ) from exc