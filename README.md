# BinSense Pro – Real-Time Urban Waste Intelligence System

BinSense Pro is a real-time streaming-based smart waste monitoring system designed to transform traditional reactive waste collection into a proactive, data-driven process.

---

## Features

- Real-time bin data simulation
- Streaming analytics using Pathway
- Dynamic risk scoring model
- Priority-based waste classification (Low, Medium, High, Critical)
- FastAPI REST backend
- Live monitoring dashboard
- Dockerized deployment
- Optional AI-powered decision summary

---

## How It Works

1. Simulated IoT bin data is streamed continuously.
2. Streaming engine processes data incrementally.
3. Risk scores are computed dynamically.
4. Bins are prioritized based on urgency.
5. Dashboard displays real-time bin status.
6. AI layer generates operational summaries (optional).

---

## Tech Stack

**Backend & Processing**
- Python
- Pathway
- FastAPI

**Frontend**
- HTML
- Tailwind CSS

**Deployment**
- Docker

**Intelligence Layer**
- OpenAI API (Optional)

---

## Run with Docker

```bash
docker build -t binsense .
docker run -p 8000:8000 binsense