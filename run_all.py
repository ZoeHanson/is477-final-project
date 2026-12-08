from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
stages = ["acquire", "profile", "clean", "integrate", "assess"]

for stage in stages:
    print(f"Running {stage}.py", flush=True)
    subprocess.run([sys.executable, f"scripts/{stage}.py"], cwd=root, check=True)

print("Running analyze.py", flush=True)
subprocess.run([sys.executable, root / "analyze.py"], cwd=root / "build", check=True)

print("Workflow complete. Results are in build/results.")
