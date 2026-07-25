from db import get_connection


class Bus:
    def add_bus(self, bus_name, starting_point, destination, departure_time, total_seats, fare):
        c = get_connection()
        cur = c.cursor()
        cur.execute(
            "insert into buses(bus_name, starting_point, destination, departure_time, total_seats, available_seats, fare) "
            "values(%s,%s,%s,%s,%s,%s,%s)",
            (bus_name, starting_point, destination, departure_time, total_seats, total_seats, fare)
        )
        c.commit()
        cur.close()
        c.close()

    def view_buses(self):
        c = get_connection()
        cur = c.cursor()
        cur.execute("select * from buses")
        data = cur.fetchall()
        cur.close()
        c.close()
        return data

    def search_bus(self, bus_id):
        c = get_connection()
        cur = c.cursor()
        cur.execute("select * from buses where id = %s", (bus_id,))
        data = cur.fetchone()
        cur.close()
        c.close()
        return data

    def search_by_route(self, starting_point, destination):
        c = get_connection()
        cur = c.cursor()
        cur.execute(
            "select * from buses where starting_point = %s and destination = %s",
            (starting_point, destination)
        )
        data = cur.fetchall()
        cur.close()
        c.close()
        return data

    def update_bus(self, bus_id, bus_name, starting_point, destination, departure_time, total_seats, fare):
        c = get_connection()
        cur = c.cursor()
        cur.execute(
            "update buses set bus_name=%s, starting_point=%s, destination=%s, departure_time=%s, "
            "total_seats=%s, fare=%s where id=%s",
            (bus_name, starting_point, destination, departure_time, total_seats, fare, bus_id)
        )
        c.commit()
        cur.close()
        c.close()

    def delete_bus(self, bus_id):
        c = get_connection()
        cur = c.cursor()
        cur.execute("delete from buses where id=%s", (bus_id,))
        c.commit()
        cur.close()
        c.close()

    def book_seat(self, bus_id, passenger_name, age, gender, phone, seats_booked, booking_date):
        c = get_connection()
        cur = c.cursor()
        cur.execute("select available_seats from buses where id=%s", (bus_id,))
        row = cur.fetchone()

        if row is None:
            cur.close()
            c.close()
            return "Bus not found"

        available = row[0]
        if seats_booked > available:
            cur.close()
            c.close()
            return f"Only {available} seat(s) available"

        cur.execute(
            "insert into bookings(bus_id, passenger_name, age, gender, phone, seats_booked, booking_date) "
            "values(%s,%s,%s,%s,%s,%s,%s)",
            (bus_id, passenger_name, age, gender, phone, seats_booked, booking_date)
        )
        cur.execute(
            "update buses set available_seats = available_seats - %s where id=%s",
            (seats_booked, bus_id)
        )
        c.commit()
        cur.close()
        c.close()
        return "Booking Confirmed"

    def view_bookings(self):
        c = get_connection()
        cur = c.cursor()
        cur.execute(
            "select bookings.id, buses.bus_name, bookings.passenger_name, bookings.age, "
            "bookings.gender, bookings.phone, bookings.seats_booked, bookings.booking_date "
            "from bookings join buses on bookings.bus_id = buses.id"
        )
        data = cur.fetchall()
        cur.close()
        c.close()
        return data

    def cancel_booking(self, booking_id):
        c = get_connection()
        cur = c.cursor()
        cur.execute("select bus_id, seats_booked from bookings where id=%s", (booking_id,))
        row = cur.fetchone()

        if row is None:
            cur.close()
            c.close()
            return "Booking not found"

        bus_id, seats_booked = row
        cur.execute("delete from bookings where id=%s", (booking_id,))
        cur.execute(
            "update buses set available_seats = available_seats + %s where id=%s",
            (seats_booked, bus_id)
        )
        c.commit()
        cur.close()
        c.close()
        return "Booking Cancelled"
