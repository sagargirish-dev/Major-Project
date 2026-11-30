from time import sleep
from uuid import uuid4

from fastapi import BackgroundTasks, FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
jobs = {}


class ResearchRequest(BaseModel):
    query: str


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/research", status_code=202)
def start_research(request: ResearchRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid4())

    jobs[job_id] = {
        "query": request.query,
        "status": "pending",
    }

    background_tasks.add_task(run_research, job_id, request.query)
    return {"id": job_id}


@app.get("/api/research/{job_id}")
def get_research(job_id: str):
    job = jobs.get(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


def run_research(job_id: str, query: str):
    sleep(10)

    jobs[job_id] = {
        "query": query,
        "status": "completed",
        "result": {
            "report": f"Sample report for: {query}",
        },
    }
