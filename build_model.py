import pickle
from og_mrf_v4_model import run_model

model = {
    "framework": "OG Modular Risk Framework v4",
    "entrypoint": run_model,
    "description": "Multi-asset risk intelligence engine supporting crypto and stocks."
}

with open("og_mrf_v4_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model artifact created")