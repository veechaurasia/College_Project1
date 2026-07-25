import streamlit as st
from bus import Bus

obj = Bus()

st.title("Delete Bus")

bus_id = st.number_input("Bus ID", 1, step=1)

if st.button("Delete"):
    obj.delete_bus(bus_id)
    st.success("Bus Deleted Successfully")
