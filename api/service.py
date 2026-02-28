from fastapi import FastAPI
import json
from llm.summary_agent import generate_summary
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

templates = Jinja2Templates(directory="api/templates")

app = FastAPI()

OUTPUT_FILE = "output_stream.jsonl"


def read_latest_data():
    try:
        with open(OUTPUT_FILE, "r") as f:
            lines = f.readlines()
            return [json.loads(line) for line in lines]
    except FileNotFoundError:
        return []


@app.get("/bins")
def get_all_bins():
    return read_latest_data()


@app.get("/critical")
def get_critical_bins():
    data = read_latest_data()
    return [bin for bin in data if bin.get("risk_level") == "CRITICAL"]


@app.get("/top")
def get_top_bins():
    data = read_latest_data()
    sorted_bins = sorted(data, key=lambda x: x.get("risk_score", 0), reverse=True)
    return sorted_bins[:3]

@app.get("/summary")
def get_summary():
    data = read_latest_data()
    return generate_summary(data)