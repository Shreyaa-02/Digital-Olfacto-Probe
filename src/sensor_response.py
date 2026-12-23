"""Correlation and sensitivity of each sensor against acetone concentration.

Correlation is Pearson's r. Sensitivity is the slope of the fitted line
(sensor reading per ppm). Uses only the Python standard library (3.10+).

Run from the repo root: python src/sensor_response.py
"""
import csv
from pathlib import Path
from statistics import correlation, linear_regression

DATA = Path(__file__).resolve().parents[1] / "data" / "acetone_calibration.csv"
SENSORS = ["MQ7", "MQ2", "MQ135", "MQ3", "MICS"]

if __name__ == "__main__":
    with open(DATA, newline="") as f:
        rows = list(csv.DictReader(f))
    ppm = [float(r["acetone_ppm"]) for r in rows]

    print(f"{len(rows)} readings\n{'Sensor':8}{'r':>8}{'Slope':>10}")
    for sensor in SENSORS:
        values = [float(r[sensor]) for r in rows]
        print(f"{sensor:8}{correlation(ppm, values):8.3f}{linear_regression(ppm, values).slope:10.4f}")
