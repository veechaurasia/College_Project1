import streamlit as st
from bus import Bus

obj = Bus()

st.title("Add Bus")

with st.form("form"):
    bus_name = st.text_input("Bus Name")
    starting_point = st.text_input("Starting Point")
    destination = st.text_input("Destination")
    departure_time = st.text_input("Departure Time (e.g. 09:30 AM)")
    total_seats = st.number_input("Total Seats", 1, 100, value=40)
    fare = st.number_input("Fare", 1.0, step=1.0)

    submit = st.form_submit_button("Save")

if submit:
    obj.add_bus(bus_name, starting_point, destination, departure_time, total_seats, fare)
    st.success("Bus Added Successfully")
