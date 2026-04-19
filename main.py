from src.preprocessing import load_and_clean, add_features
from src.anomaly_detection import zscore_anomaly

df = load_and_clean("data/raw/climate_data.csv")
df = add_features(df)
df = zscore_anomaly(df)

print("Pipeline working successfully!")