import json
import random
import time
from datetime import datetime

ZONES = {
    "B01": "Hospital",
    "B02": "Market",
    "B03": "Residential",
    "B04": "School",
    "B05": "Market",
    "B06": "Residential",
    "B07": "BusStand",
    "B08": "Hospital",
    "B09": "Residential",
    "B10": "Market"
}

bin_levels = {bin_id: random.randint(20, 60) for bin_id in ZONES}

def stream_to_file():
    with open("bin_stream.jsonl", "a") as f:
        while True:
            for bin_id in ZONES:
                bin_levels[bin_id] += random.uniform(0.5, 3.0)
                bin_levels[bin_id] = min(bin_levels[bin_id], 100)

                event = {
                    "bin_id": bin_id,
                    "zone": ZONES[bin_id],
                    "fill_percentage": round(bin_levels[bin_id], 2),
                    "temperature": random.randint(25, 45),
                    "timestamp": datetime.now().isoformat()
                }

                f.write(json.dumps(event) + "\n")
                f.flush()

            time.sleep(2)