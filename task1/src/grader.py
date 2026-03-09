import subprocess
import venv
import os
import shutil

def run_grader(req_file):
    env_dir = "grader_env"
    
    # 1. Clean start
    if os.path.exists(env_dir): 
        shutil.rmtree(env_dir)
    
    # 2. Create Sandbox
    venv.create(env_dir, with_pip=True)
    pip_path = os.path.join(env_dir, "bin", "pip")
    python_path = os.path.join(env_dir, "bin", "python")
    
    # 3. Attempt Installation
    print(f"\n--- Testing {req_file} ---")
    result = subprocess.run([pip_path, "install", "-r", req_file], 
                            capture_output=True, text=True)
    
    # 4. Debug: Print the error if installation fails
    if result.returncode != 0:
        print("RESULT: Install Failed")
        print("--- PIP ERROR LOG START ---")
        print(result.stderr)
        print("--- PIP ERROR LOG END ---")
        return False
        
    # 5. Verify Imports
    test = subprocess.run([python_path, "-c", "import torch; import sklearn; print('Imports Successful')"], 
                          capture_output=True, text=True)
    
    if test.returncode == 0:
        print("RESULT: Success!")
        return True
    else:
        print("RESULT: Import Failed")
        print(test.stderr)
        return False

# Main Execution Loop
if __name__ == "__main__":
    submissions_dir = "submissions"
    for file in os.listdir(submissions_dir):
        if file.endswith(".txt"):
            run_grader(os.path.join(submissions_dir, file))