"""FraudMLP - the M3 stage-2 winner architecture. Final Linear returns a LOGIT:
apply torch.sigmoid exactly once, at inference time (BCEWithLogitsLoss)."""
import torch
from torch import nn


def build_fraud_mlp(input_size: int, hidden_size: int, n_layers: int,
                    dropout: float, activation: str = "relu"):
    act = {"relu": nn.ReLU, "gelu": nn.GELU}[activation]
    layers = [nn.Linear(input_size, hidden_size), act()]
    for _ in range(n_layers - 1):
        layers += [nn.Linear(hidden_size, hidden_size), act()]
        if dropout > 0:
            layers.append(nn.Dropout(dropout))
    layers.append(nn.Linear(hidden_size, 1))       # raw logit
    return nn.Sequential(*layers)


class FraudMLP(nn.Module):
    def __init__(self, input_size: int, hidden_size: int, n_layers: int,
                 dropout: float, activation: str = "relu"):
        super().__init__()
        self.network = build_fraud_mlp(input_size, hidden_size, n_layers, dropout, activation)

    def forward(self, x):
        return self.network(x)


def audit_state_dict(state: dict, config: dict) -> dict:
    """Checks a state_dict BEFORE it is served. report['ok'] False on any problem.
    config keys: input_size (55), hidden_size (256), n_layers (3), dropout (0.4), activation."""
    problems = []
    # The saved winner is a FraudMLP state_dict - keys carry the `network.` prefix.
    # Build expected from the WRAPPER (same object the service constructs), not the bare Sequential.
    expected = FraudMLP(config["input_size"], config["hidden_size"],
                        config["n_layers"], config["dropout"], config["activation"]).state_dict()
    if sorted(state.keys()) != sorted(expected.keys()):
        problems.append(f"unexpected keys: {sorted(state.keys())} (expected {sorted(expected.keys())})")
    n_params = sum(t.numel() for t in state.values())
    n_nonfinite = int(sum((~torch.isfinite(t)).sum().item() for t in state.values()))
    if n_nonfinite:
        problems.append(f"{n_nonfinite:,} of {n_params:,} parameters are NaN/Inf")
    for k in expected:
        if k in state and state[k].shape != expected[k].shape:
            problems.append(f"shape {k}: {tuple(state[k].shape)} != {tuple(expected[k].shape)}")
    return {"ok": not problems, "hidden_size": config["hidden_size"], "n_params": n_params,
            "n_nonfinite": n_nonfinite, "problems": problems}