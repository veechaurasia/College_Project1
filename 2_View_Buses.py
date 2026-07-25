import streamlit as st
import pandas as pd
from bus import Bus

obj = Bus()
data = obj.view_buses()

df = pd.DataFrame(
    data,
    columns=["ID", "Bus Name", "Starting Point", "Destination", "Departure Time", "Total Seats", "Available Seats", "Fare"]
)

st.title("View Buses")
st.dataframe(df, use_container_width=True)
