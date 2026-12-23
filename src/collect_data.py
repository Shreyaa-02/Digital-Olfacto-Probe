"""Log sensor readings from the Arduino to an Excel file.

Example: python src/collect_data.py --port COM3 --out 1_1.xlsx
Files are named <person>_<reading>.xlsx, which is what preprocess.py expects.
"""
import argparse
import time

import pandas as pd
import serial

COLUMNS = ["Time (s)", "MQ3", "MQ7", "MQ2", "MQ135", "MICS"]


def collect(port, duration_seconds):
    rows = []
    with serial.Serial(port, 9600, timeout=1) as ser:
        time.sleep(2)  # let the connection settle
        start = time.time()
        print("Starting data collection...")
        try:
            while time.time() - start <= duration_seconds:
                values = ser.readline().decode("utf-8", errors="ignore").strip().split(",")
                if len(values) != 5:
                    continue
                try:
                    readings = [float(v) for v in values]
                except ValueError:
                    continue
                rows.append([time.time() - start] + readings)
                print(values)
        except KeyboardInterrupt:
            print("Stopped by the user.")
    return pd.DataFrame(rows, columns=COLUMNS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM3")
    parser.add_argument("--out", required=True)
    parser.add_argument("--seconds", type=int, default=600)
    args = parser.parse_args()
    collect(args.port, args.seconds).to_excel(args.out, index=False)
    print(f"Saved {args.out}")
