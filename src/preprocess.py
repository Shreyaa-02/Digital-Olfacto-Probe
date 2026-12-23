"""Compare DWT, Savitzky-Golay and Butterworth filters on the breath readings.

Averages the three readings for each person, applies each filter, and prints
signal-to-noise ratio and variance reduction for every sensor.

The breath recordings are not in this repo (see data/README.md).
Example: python src/preprocess.py --folder path/to/recordings
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from pywt import wavedec, waverec
from scipy.signal import butter, filtfilt, savgol_filter

SENSORS = ["MQ3", "MQ7", "MQ2", "MQ135", "MICS"]


def average_readings(folder, person, readings=3):
    frames = [pd.read_excel(folder / f"{person}_{r}.xlsx")[SENSORS] for r in range(1, readings + 1)]
    return sum(frames).dropna() / readings


def dwt(x, wavelet="db1", level=1):
    return waverec(wavedec(x, wavelet, level=level), wavelet)[: len(x)]


def savgol(x):
    return savgol_filter(x, window_length=11, polyorder=2)


def butterworth(x, cutoff=0.1, fs=1.0, order=4):
    b, a = butter(order, cutoff / (0.5 * fs), btype="low")
    return filtfilt(b, a, x)


def snr_db(original, filtered):
    return 10 * np.log10(np.mean(original**2) / np.mean((original - filtered) ** 2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, required=True)
    parser.add_argument("--people", type=int, default=7)
    args = parser.parse_args()

    filters = {"DWT": dwt, "Savitzky-Golay": savgol, "Butterworth": butterworth}
    for person in range(1, args.people + 1):
        averaged = average_readings(args.folder, person)
        for sensor in SENSORS:
            x = averaged[sensor].to_numpy(dtype=float)
            for name, apply_filter in filters.items():
                y = apply_filter(x)
                print(
                    f"Person {person} {sensor:6} {name:15} "
                    f"SNR {snr_db(x, y):6.2f} dB  variance reduction {x.var() - y.var():.4f}"
                )
