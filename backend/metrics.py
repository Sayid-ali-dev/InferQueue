from prometheus_client import Counter, Histogram, Gauge

jobs_submitted = Counter(
    "inferqueue_jobs_submitted_total",
    "Total number of jobs submitted"
)

jobs_completed = Counter(
    "inferqueue_jobs_completed_total",
    "Total number of jobs completed"
)

jobs_failed = Counter(
    "inferqueue_jobs_failed_total",
    "Total number of jobs failed"
)

queue_depth = Gauge (
    "inferqueue_queue_depth",
    "Current number of jobs waiting in the queue"
)

job_processing_time = Histogram(
    "inferqueue_job_processing_seconds",
    "Time taken to process a job"
)