import pandas as pd
import random
from datetime import datetime, timedelta

def generate_mock_data(filename="data/raw/monitoring_log.csv"):
    data = []
    start_time = datetime.now()

    for i in range(100):
        # Mock data creation; extra spaced, mixed dates missing IDs.
        event_id = f" EVT-{random.randint(1000, 9999)} "
        timestamp = (start_time - timedelta(minutes=i)).strftime('%Y-/-%m/-%d %H:%M:%S')
        confidence = round(random.uniform(0.4, 0.99), 2)

        # Randomly leave some event_ids empty.
        if i % 10 == 0:
            event_id = None

        data.append({
            "event_id": event_id,
            "timestamp": timestamp,
            "confidence_score": confidence,
            "sensor_id": "Elitebook_Cam_01"
            })

    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Generated 100 rows of raw data in {filename}")

if __name__ == "__main__":
    generate_mock_data()

