import streamlit as st
from bus import Bus

obj = Bus()

st.title("Search Bus")

tab1, tab2 = st.tabs(["Search by ID", "Search by Route"])

with tab1:
    bus_id = st.number_input("Bus ID", 1, step=1)
    if st.button("Search"):
        data = obj.search_bus(bus_id)
        if data:
            st.write({
                "ID": data[0], "Bus Name": data[1], "Starting Point": data[2], "Destination": data[3],
                "Departure Time": data[4], "Total Seats": data[5], "Available Seats": data[6], "Fare": data[7]
            })
        else:
            st.error("Bus Not Found")

with tab2:
    starting_point = st.text_input("From")
    destination = st.text_input("To")
    if st.button("Find Buses"):
        results = obj.search_by_route(starting_point, destination)
        if results:
            for row in results:
                st.write({
                    "ID": row[0], "Bus Name": row[1], "Starting Point": row[2], "Destination": row[3],
                    "Departure Time": row[4], "Total Seats": row[5], "Available Seats": row[6], "Fare": row[7]
                })
        else:
            st.error("No Buses Found on This Route")
