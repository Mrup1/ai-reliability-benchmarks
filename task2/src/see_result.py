import json, os
for file in os.listdir("results"):
    with open(f"results/{file}") as f:
        data = json.load(f)
        print(f"\n--- {file} ---")
        print(f"Strategy: {data['strategy_explanation']}")