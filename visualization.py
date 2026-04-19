import plotly.express as px

def plot_temperature(df):
    return px.line(df, x='Date', y='Temperature', title="Temperature Trend")

def plot_heatmap(df):
    pivot = df.pivot_table(values='Temperature', index='Month', columns='Year', aggfunc='mean')
    return px.imshow(pivot, title="Temperature Heatmap")

def plot_correlation(df):
    corr = df[['Temperature','Rainfall','Humidity','Wind_Speed','Pressure']].corr()
    return px.imshow(corr, text_auto=True, title="Correlation Matrix")