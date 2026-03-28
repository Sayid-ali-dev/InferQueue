# InferQueue

A distributed ML task queue system for asynchronous inference job processing. Built with FastAPI, Redis, and custom Python workers — monitored in real time with Prometheus and Grafana.

## Demo

![InferQueue Dashboard](https://i.imgur.com/placeholder.png)

## Architecture
```
Client → FastAPI → Redis Queue → Python Workers → Result Storage
                                                        ↓
                     Prometheus ← metrics ← Workers + Backend
                         ↓
                      Grafana Dashboard
```

## Tech Stack

| Layer | Technology |
|---|---|
| API | FastAPI |
| Queue | Redis |
| Workers | Python (custom, no Celery) |
| Observability | Prometheus + Grafana |
| Frontend | React |
| Infrastructure | Docker Compose |

## Features

- Submit ML inference jobs via REST API or React frontend
- Jobs processed asynchronously by independent Python workers
- Real-time status polling — pending → processing → complete
- Live Grafana dashboard tracking queue depth, throughput, and processing time
- Fault-tolerant workers with retry logic and error handling
- Two workers running in parallel for concurrent job processing

## Running Locally

### Prerequisites
- Docker
- Docker Compose

### Start the system
```bash
docker-compose up --build
```

### Access the services

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| API Docs | http://localhost:8000/docs |
| Grafana | http://localhost:3001 |
| Prometheus | http://localhost:9090 |

Grafana login: `admin` / `admin`

## Project Structure
```
InferQueue/
├── backend/
│   ├── main.py        # FastAPI endpoints
│   ├── worker.py      # Job processor
│   ├── metrics.py     # Prometheus metrics
│   └── requirements.txt
├── frontend/          # React app
├── prometheus/        # Prometheus config
├── grafana/           # Dashboard config
└── docker-compose.yml
```

## API

### Submit a job
```
POST /jobs
{
  "task_type": "summarize",
  "payload": "text to process"
}
```

### Check job status
```
GET /jobs/{job_id}
```
