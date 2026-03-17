import pickle
import json
import sys

with open("og_mrf_v4_model.pkl","rb") as f:
    model = pickle.load(f)

input_data = json.load(sys.stdin)

# call the model entrypoint
result = model["entrypoint"](input_data)

print(json.dumps(result))