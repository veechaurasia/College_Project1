import streamlit as st
from bus import Bus

obj = Bus()

st.title("Update Bus")

bus_id = st.number_input("Bus ID", 1, step=1)

if st.button("Load"):
    st.session_state.bus = obj.search_bus(bus_id)

if "bus" in st.session_state and st.session_state.bus:
    b = st.session_state.bus

    with st.form("update"):
        bus_name = st.text_input("Bus Name", b[1])
        starting_point = st.text_input("Starting Point", b[2])
        destination = st.text_input("Destination", b[3])
        departure_time = st.text_input("Departure Time", b[4])
        total_seats = st.number_input("Total Seats", 1, 100, value=b[5])
        fare = st.number_input("Fare", 1.0, step=1.0, value=float(b[7]))
        submit = st.form_submit_button("Update")

    if submit:
        obj.update_bus(bus_id, bus_name, starting_point, destination, departure_time, total_seats, fare)
        st.success("Updated Successfully")
