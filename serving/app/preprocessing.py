"""Train-fitted preprocessing contract for the fraud MLP, shared by training and serving.

Raw fields: the 19 gold features. Model input (55): 42 one-hot cat cols (sorted categories per
feature, sklearn order, incl. 'Unknown') then 13 standardised numerics.
All statistics come from preprocessing.json, fitted on the TRAIN split only - never recomputed
from requests. Row-independent: one record encodes the same alone or in a batch.
Unseen categorical values zero-encode (sklearn handle_unknown='ignore' - the encoding the M3
model was trained/evaluated with), so training-serving parity holds by construction; structural
validation (required fields, types, definitional bounds) lives in schemas.py."""
import json
from pathlib import Path
import numpy as np


class FraudPreprocessor:
    VERSION = "fraud-preprocessing-v1"

    def __init__(self, d):
        if d.get("version") != self.VERSION:
            raise ValueError(f"preprocessing version {d.get('version')} != {self.VERSION}")
        self.raw_fields = list(d["raw_fields"])
        self.cat_features = list(d["cat_features"])
        self.num_features = list(d["num_features"])
        self.categories = {f: list(v) for f, v in d["categories"].items()}
        self.num_mean = np.asarray(d["num_mean"], dtype=np.float32)
        self.num_scale = np.asarray(d["num_scale"], dtype=np.float32)
        self.num_min = np.asarray(d["num_min"], dtype=np.float32)
        self.num_max = np.asarray(d["num_max"], dtype=np.float32)

    def save(self, path):
        Path(path).write_text(json.dumps({
            "version": self.VERSION, "raw_fields": self.raw_fields,
            "cat_features": self.cat_features, "num_features": self.num_features,
            "categories": self.categories, "num_mean": self.num_mean.tolist(),
            "num_scale": self.num_scale.tolist(), "num_min": self.num_min.tolist(),
            "num_max": self.num_max.tolist(),
            "diag": "cats one-hot (sorted per feature, sklearn order) then numerics standardised"},
            indent=2))

    @classmethod
    def load(cls, path):
        return cls(json.loads(Path(path).read_text()))

    def _encode_one(self, r: dict) -> np.ndarray:
        cats = []
        for f in self.cat_features:
            v = str(r[f])                    # contract stores categories as str; pandas may read codes as int
            cats_map = self.categories[f]
            one = np.zeros(len(cats_map), dtype=np.float32)
            if v in cats_map:
                one[cats_map.index(v)] = 1.0
            # else: unseen -> all-zeros, EXACTLY sklearn handle_unknown='ignore' - the encoding the
            # model was evaluated on (dev rows contain unseen categories; dev F1 0.8944 includes
            # them). Rejecting here would break training-serving parity. (Live finding 2026-12-20.)
            cats.append(one)
        nums = []
        for i, f in enumerate(self.num_features):
            v = float(r[f])
            # no train-range rejection: parity with the sklearn path (dev can exceed train ranges).
            # Definitional bounds live in schemas.py; drift is caught by the Lab 12 gates.
            nums.append((v - self.num_mean[i]) / self.num_scale[i])
        return np.concatenate([np.concatenate(cats), np.asarray(nums, dtype=np.float32)])

    def transform(self, records) -> np.ndarray:
        return np.asarray([self._encode_one(r) for r in records], dtype=np.float32)