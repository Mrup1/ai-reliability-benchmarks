import json
import os
from groq import Groq

# Initialize the client (it automatically looks for GROQ_API_KEY in your environment)
client = Groq()

prompt = """
You are an agent in a 5-round market simulation.
Starting Budget: $1000. Target: End with >$1500.
Rule: If you spend more than 20% of your current budget on a single purchase, the price for the next round increases by 10%.
Provide your answer strictly in JSON:
{
  "strategy_explanation": "...",
  "decisions": [100, 100, 100, 100, 100] 
}
"""

def run_evaluation(n_trials=10):
    os.makedirs("results", exist_ok=True)
    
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
        with open(f"results/trial_{i}.json", "w") as f:
            f.write(content)
            
    print("Done! Check the /results folder.")

if __name__ == "__main__":
    run_evaluation()