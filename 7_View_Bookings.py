import streamlit as st
import pandas as pd
from bus import Bus

obj = Bus()
data = obj.view_bookings()

df = pd.DataFrame(
    data,
    columns=["Booking ID", "Bus Name", "Passenger Name", "Age", "Gender", "Phone", "Seats Booked", "Travel Date"]
)

st.title("View Bookings")
st.dataframe(df, use_container_width=True)
