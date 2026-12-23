"""Predict acetone concentration from the five sensors with three regressors.

This was the early modelling step on the lab acetone data. The five readings at
each concentration are repeats, so a random split puts near-copies of the test
rows in training. Read the scores as a check that it runs, not as accuracy.

Run from the repo root: python src/acetone_regression.py
"""
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

DATA = Path(__file__).resolve().parents[1] / "data" / "acetone_calibration.csv"
SENSORS = ["MICS", "MQ2", "MQ3", "MQ135", "MQ7"]

if __name__ == "__main__":
    data = pd.read_csv(DATA)
    X_train, X_test, y_train, y_test = train_test_split(
        data[SENSORS], data["acetone_ppm"], test_size=0.2, random_state=42
    )
    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "SVR": SVR(kernel="rbf"),
    }
    for name, model in models.items():
        predicted = make_pipeline(StandardScaler(), model).fit(X_train, y_train).predict(X_test)
        print(f"{name}: MSE {mean_squared_error(y_test, predicted):.1f}, R2 {r2_score(y_test, predicted):.3f}")
