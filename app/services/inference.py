import sys
from pathlib import Path

# Add ml_platform/ to sys.path so we can import from ml/
ML_PLATFORM_ROOT = Path(__file__).resolve().parents[2]
if str(ML_PLATFORM_ROOT) not in sys.path:
    sys.path.insert(0, str(ML_PLATFORM_ROOT))

import torch
from functools import lru_cache
from ml.model import IncomeNet

FEATURE_ORDER = [
    "age",
    "education_num",
    "capital_gain",
    "capital_loss",
    "hours_per_week"
]

ARTIFACTS_DIR = ML_PLATFORM_ROOT / "ml" / "artifacts"

@lru_cache
def load_artifacts():
    model = IncomeNet()
    model.load_state_dict(
        torch.load(ARTIFACTS_DIR / "model.pt", map_location="cpu")
    )
    model.eval()

    norm = torch.load(ARTIFACTS_DIR / "norm.pt", map_location="cpu")
    mean = norm["mean"]
    std = norm["std"]

    return model, mean, std


def predict(feature_map: dict) -> float:
    x = torch.tensor(
        [[feature_map[f] for f in FEATURE_ORDER]],
        dtype=torch.float32
    )

    model, mean, std = load_artifacts()

    # same normalization as training
    x_norm = (x - mean) / std

    with torch.no_grad():
        logit = model(x_norm)
        prob = torch.sigmoid(logit).item()

    return prob
