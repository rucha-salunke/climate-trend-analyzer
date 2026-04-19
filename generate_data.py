import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2000-01-01", end="2020-12-31", freq='D')

df = pd.DataFrame({
    "Date": dates,
    "Temperature": 25 + 10*np.sin(np.linspace(0, 50, len(dates))) + np.random.normal(0, 2, len(dates)),
    "Rainfall": np.random.gamma(2, 2, len(dates)),
    "Humidity": np.random.uniform(40, 90, len(dates)),
    "Wind_Speed": np.random.uniform(5, 20, len(dates)),
    "Pressure": np.random.normal(1013, 5, len(dates)),
    "City": "Agra"
})

df.to_csv("data/raw/climate_data.csv", index=False)
print("Dataset created!")