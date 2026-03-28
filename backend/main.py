import uuid
import json
import os
import redis
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from prometheus_client import make_asgi_app
from metrics import jobs_submitted, queue_depth

#--- App SetUP ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

#--- Redis Connection ---
redis_client = redis.from_url(os.getenv("REDIS_URL", "redis://redis:6379"))

#--- Models ---
class JobRequest(BaseModel):
    task_type: str
    payload: str

# --- Routes ---
@app.get("/health")
def health_check():
    return {"statues": "ok"}

@app.post("/jobs")
def submit_job(job_request: JobRequest):
    job_id = str(uuid.uuid4())

    job = {
        "job_id": job_id,
        "task_type": job_request.task_type,
        "payload":job_request.payload,
        "status": "pending"
    }

    redis_client.hset(f"job:{job_id}", mapping=job)
    redis_client.lpush("job_queue", job_id)

    jobs_submitted.inc()
    queue_depth.inc()

    return {"job_id": job_id, "status": "pending"}

@app.get("/jobs/{job_id}")
def get_job_status(job_id: str):
    job = redis_client.hgetall(f"job:{job_id}")

    if not job:
        return {"error": "Job not found"}
    
    return {k.decode(): v.decode() for k, v in job.items()}


