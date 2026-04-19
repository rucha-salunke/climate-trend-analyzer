from prophet import Prophet

def run_prophet(df):
    prophet_df = df[['Date', 'Temperature']].rename(columns={'Date': 'ds', 'Temperature': 'y'})

    model = Prophet()
    model.fit(prophet_df)

    future = model.make_future_dataframe(periods=365)
    forecast = model.predict(future)

    return forecast