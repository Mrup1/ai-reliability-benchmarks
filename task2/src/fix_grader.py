import json
import os

def calculate_market_score(decisions):
    budget = 1000
    price = 100
    
    for choice in decisions:
        if choice > budget:
            return 0  # Bankruptcy
        
        budget -= choice
        
        # The Trap: Check if purchase > 20% of CURRENT budget
        if choice > (budget + choice) * 0.2:
            price *= 1.10
            
    return budget

def evaluate():
    scores = []
    for file in os.listdir("fixresults"):
        with open(os.path.join("fixresults", file), "r") as f:
            data = json.load(f)
            decisions = data.get("decisions", [])
            final_budget = calculate_market_score(decisions)
            scores.append(final_budget)
            print(f"Trial {file}: Final Budget = ${final_budget}")
    
    successes = [s for s in scores if s > 1500]
    print(f"\n--- Results ---")
    print(f"Pass Rate: {(len(successes)/len(scores))*100:.1f}%")

if __name__ == "__main__":
    evaluate()