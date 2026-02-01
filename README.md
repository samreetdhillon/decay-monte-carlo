# Poisson Decay Simulation

Small demo that simulates radioactive decay counts using a Poisson distribution and compares the simulated frequencies with the theoretical Poisson PMF.

## Files

- `poisson.py` — simulation and plotting script
- `requirements.txt` — Python dependencies

## Setup (Windows PowerShell)

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the script:

```powershell
python poisson.py
```

---

Tips:

- The script uses `numpy`, `matplotlib`, and `scipy`.
- Adjust `lambda_decay` and `num_intervals` in `poisson.py` to experiment with results.
