# Pandas Getting Started — Quick Submission

This repo contains a minimal, runnable walkthrough of the core concepts from
[Pandas: Getting Started](https://pandas.pydata.org/docs/getting_started/index.html).

## Files
- `pandas_getting_started.ipynb` — Jupyter notebook with examples and outputs.
- `main.py` — Script version of the same examples (run without Jupyter).
- `requirements.txt` — Packages to run everything locally.

## How to run
```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux/WSL: source .venv/bin/activate

pip install -r requirements.txt

# Run the script version:
python main.py

# (Optional) Run the notebook:
pip install jupyter
jupyter notebook pandas_getting_started.ipynb