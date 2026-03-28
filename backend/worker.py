import os 
import time
import redis 
from metrics import jobs_completed, jobs_failed, queue_depth, job_processing_time

redis_client = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379"),
    decode_responses=True
)

def process_job(job_id):
    redis_client.hset(f"job:{job_id}", "status", "processing")
    queue_depth.dec()

    start_time = time.time()

    try:
        job = redis_client.hgetall(f"job:{job_id}")
        task_type = job["task_type"]
        payload = job["payload"]

        time.sleep(2)
        result = f"Processed [{task_type}]: {payload[:50]}"

        redis_client.hset(f"job:{job_id}", mapping={"status": "complete", "result": result})
        jobs_completed.inc()

    except Exception as e:
        redis_client.hset(f"job:{job_id}", mapping={"status": "failed", "error": str(e)})
        jobs_failed.inc()

    finally:
        duration = time.time() - start_time
        job_processing_time.observe(duration)

def run_worker():
    print("Worker started, waiting for jobs...")
    while True:
        job = redis_client.brpop("job_queue", timeout=5)

        if job:
            _,job_id = job
            print(f"Picked up job: {job_id}")
            process_job(job_id)

if __name__ == "__main__":
    run_worker()

