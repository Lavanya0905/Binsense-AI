import threading
import pathway as pw
import uvicorn

from simulation.multi_bin_stream import stream_to_file
from core.ingestion import create_stream
from api.service import app


def run_pathway():
    table = create_stream()
    pw.io.jsonlines.write(table, "output_stream.jsonl")
    pw.run()


if __name__ == "__main__":

    # Start simulator
    threading.Thread(target=stream_to_file, daemon=True).start()

    # Start Pathway engine in background
    threading.Thread(target=run_pathway, daemon=True).start()

    # Start FastAPI server
    uvicorn.run(app, host="0.0.0.0", port=8000)