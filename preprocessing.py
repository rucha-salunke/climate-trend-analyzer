import pandas as pd

def load_and_clean(path):
    df = pd.read_csv(path)
    df['Date'] = pd.to_datetime(df['Date'])

    # ✅ FIXED
    df = df.ffill()

    return df


def add_features(df):
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month

    def get_season(month):
        if month in [12, 1, 2]:
            return 'Winter'
        elif month in [3, 4, 5]:
            return 'Summer'
        elif month in [6, 7, 8, 9]:
            return 'Monsoon'
        else:
            return 'Autumn'

    df['Season'] = df['Month'].apply(get_season)

    df['Temp_Rolling'] = df['Temperature'].rolling(30).mean()
    df['Temp_Lag1'] = df['Temperature'].shift(1)

    return df