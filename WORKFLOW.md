# Reproducing the project

Use the Python version in python-version.txt. From the repository root, run:

```bash
python -m pip install -r requirements.txt
python run_all.py
```

The workflow downloads and verifies the raw data, profiles and cleans each dataset, joins the tables, checks the results against the milestone files, and runs analyze.py. Regenerated tables are in build/data/. Graphs and QA results are in build/results/.
