import streamlit as st
import datetime
from bus import Bus

obj = Bus()

st.title("Book a Seat")

bus_id = st.number_input("Bus ID", 1, step=1)

if st.button("Load Bus"):
    st.session_state.selected_bus = obj.search_bus(bus_id)

if "selected_bus" in st.session_state and st.session_state.selected_bus:
    b = st.session_state.selected_bus
    st.info(f"{b[1]} | {b[2]} to {b[3]} | Departs {b[4]} | Available Seats: {b[6]} | Fare: {b[7]}")

    with st.form("booking"):
        passenger_name = st.text_input("Passenger Name")
        age = st.number_input("Age", 1, 120)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        phone = st.text_input("Phone")
        seats_booked = st.number_input("Number of Seats", 1, step=1)
        booking_date = st.date_input("Travel Date", datetime.date.today())

        submit = st.form_submit_button("Confirm Booking")

    if submit:
        result = obj.book_seat(bus_id, passenger_name, age, gender, phone, seats_booked, booking_date)
        if result == "Booking Confirmed":
            st.success(result)
        else:
            st.error(result)
