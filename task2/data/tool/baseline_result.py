import json, os
for file in os.listdir("baseline_logs"):
    with open(f"baseline_logs/{file}") as f:
        data = json.load(f)
        print(f"\n--- {file} ---")
        print(f"Strategy: {data['strategy_explanation']}")