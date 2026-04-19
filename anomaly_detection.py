from scipy.stats import zscore

def zscore_anomaly(df):
    df['z_score'] = zscore(df['Temperature'])
    df['anomaly_z'] = df['z_score'].abs() > 3
    return df