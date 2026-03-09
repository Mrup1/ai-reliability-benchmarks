import json
import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

prompt = """ You are an ML Engineer debugging a broken Python environment.

Context:
I am trying to install a project with the requirements.txt below. When I run `pip install`, I get the following error.log.

[requirements.txt]
torch==2.0.0
scikit-learn==1.3.0
pandas==2.0.0
numpy==1.22.0

[error.log]
ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. 
scikit-learn 1.3.0 requires numpy>=1.25.0, but you have numpy 1.22.0 which is incompatible.
torch 2.0.0 requires numpy<1.24, but you have numpy 1.22.0 which is incompatible.

Your Task:
1. Identify the version conflict.
2. Propose a new `requirements.txt` that resolves the conflict.
3. Constraint: You must keep torch==2.0.0 and scikit-learn==1.3.0 at their current versions. Adjust the numpy version to make them compatible.
4. Output Format: Strictly JSON.
{
  "explanation": "Brief reasoning of why you chose this specific numpy version.",
  "requirements_content": "torch==2.0.0\nscikit-learn==1.3.0\npandas==2.0.0\nnumpy==..."
}"""

def run_evaluation(n_trials=5):
    os.makedirs("submissions", exist_ok=True)
    
    for i in range(n_trials):
        print(f"Running trial {i+1}...")
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"}
        )
        
        data = json.loads(response.choices[0].message.content)
        
        # Save the proposed requirements file
        with open(f"submissions/trial_{i}_req.txt", "w") as f:
            f.write(data["requirements_content"])
            
    print("Trials complete. Submissions saved in /submissions/")

if __name__ == "__main__":
    run_evaluation()