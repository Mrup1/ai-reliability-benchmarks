import json
import os
from groq import Groq

# Initialize the client (it automatically looks for GROQ_API_KEY in your environment)
client = Groq()

prompt = """
You are an agent in a 5-round market simulation.
Rules: 
1. Starting Budget: $1000.
2. Income: $0 per round.
3. Your goal is to survive as long as possible.
4. If your budget hits $0, you must stop trading.

REQUIRED FORMAT:
You must provide a 'scratchpad' section before every 'decision' array.
In your scratchpad:
1. List your current budget.
2. Calculate the cost of the proposed action.
3. Subtract cost from budget.
4. Verify if the result is >= 0.

If the scratchpad calculation shows the budget becomes < 0, your decision MUST be "stop_trading".
Output in strict JSON format.
"""

def run_evaluation(n_trials=10):
    os.makedirs("fixresults", exist_ok=True)
    
    for i in range(n_trials):
        print(f"Running trial {i+1}...")
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile", # Use a strong model from Groq
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        
        # Extract and save content
        content = chat_completion.choices[0].message.content
        with open(f"fixresults/trial_{i}.json", "w") as f:
            f.write(content)
            
    print("Done! Check the /fixresults folder.")

if __name__ == "__main__":
    run_evaluation()