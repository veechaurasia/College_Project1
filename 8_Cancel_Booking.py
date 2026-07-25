import streamlit as st
from bus import Bus

obj = Bus()

st.title("Cancel Booking")

booking_id = st.number_input("Booking ID", 1, step=1)

if st.button("Cancel"):
    result = obj.cancel_booking(booking_id)
    if result == "Booking Cancelled":
        st.success(result)
    else:
        st.error(result)
