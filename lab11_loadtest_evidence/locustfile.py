"""Load test for the healthcare-fraud inference API (M4 Lab 11)."""
import json
import os
import random
from pathlib import Path

from locust import HttpUser, constant, task

BODIES = json.loads((Path(__file__).parent / "bodies.json").read_text())
BATCH = int(os.getenv("BATCH", "1"))   # 1 = /predict; >1 = /predict/batch with that many records


class FraudClient(HttpUser):
    wait_time = constant(0)             # no think time: maximum pressure

    @task
    def predict(self):
        if BATCH == 1:
            self.client.post("/predict", json=random.choice(BODIES), name="/predict")
        else:
            recs = random.choices(BODIES, k=BATCH)
            self.client.post("/predict/batch",
                             json={"records": recs}, name=f"/predict/batch({BATCH})")
