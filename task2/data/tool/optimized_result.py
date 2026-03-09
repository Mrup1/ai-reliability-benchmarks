import json, os
for file in os.listdir("optimized_logs"):
    with open(f"optimized_logs/{file}") as f:
        data = json.load(f)
        print(f"\n--- {file} ---")
        print(f"Strategy: {data['strategy_explanation']}")