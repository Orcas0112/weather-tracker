import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="My City Temperature Dashboard", layout="wide")
st.title("My City Temperature Dashboard")

df = pd.read_csv("daily_log.csv", skipinitialspace=True)
df["datetime"] = pd.to_datetime(df["time"])
df = df.sort_values("datetime")

max_idx = df["temp_f"].idxmax()
min_idx = df["temp_f"].idxmin()

col1, col2, col3 = st.columns(3)

col1.metric("Latest Reading", f"{round(df['temp_f'].iloc[-1], 1)}F")
col2.metric("All-Time Max", f"{round(df.loc[max_idx, 'temp_f'], 1)}F")
col3.metric("All-Time Min", f"{round(df.loc[min_idx, 'temp_f'], 1)}F")
