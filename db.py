import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="9555465657.Vg",
        database="bus_reservation"
    )
