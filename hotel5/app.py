# app.py
import streamlit as st
import pandas as pd
from datetime import datetime

# ====== PAGE CONFIG ======
st.set_page_config(page_title="🏨 Hotel Management System", layout="wide")

st.title("🏨 Hotel Management System")
st.sidebar.header("Navigation")

# ====== MENU ======
menu = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Rooms", "Guests", "Customers", "Settings"]
)

# ====== DATA STORAGE (Temporary using session_state) ======
if "rooms" not in st.session_state:
    st.session_state.rooms = []
if "guests" not in st.session_state:
    st.session_state.guests = []
if "customers" not in st.session_state:
    st.session_state.customers = []

# ====== DASHBOARD ======
if menu == "Dashboard":
    st.subheader("📊 Overview")
    total_rooms = len(st.session_state.rooms)
    occupied = len([r for r in st.session_state.rooms if r.get("status") == "Occupied"])
    available = total_rooms - occupied
    total_guests = len(st.session_state.guests)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Rooms", total_rooms)
    col2.metric("Available", available)
    col3.metric("Occupied", occupied)
    col4.metric("Guests", total_guests)

# ====== ROOMS ======
elif menu == "Rooms":
    st.subheader("🛏️ Manage Rooms")
    with st.form("room_form"):
        room_id = st.text_input("Room ID")
        room_type = st.selectbox("Room Type", ["Standard", "Deluxe", "Suite"])
        price = st.number_input("Price per night", min_value=0)
        status = st.selectbox("Status", ["Available", "Occupied", "Maintenance"])
        submitted = st.form_submit_button("Add / Update Room")

        if submitted:
            existing = next((r for r in st.session_state.rooms if r["id"] == room_id), None)
            new_room = {"id": room_id, "type": room_type, "price": price, "status": status}
            if existing:
                existing.update(new_room)
                st.success(f"Room {room_id} updated!")
            else:
                st.session_state.rooms.append(new_room)
                st.success(f"Room {room_id} added!")

    if st.session_state.rooms:
        df = pd.DataFrame(st.session_state.rooms)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No rooms added yet.")

# ====== GUESTS ======
elif menu == "Guests":
    st.subheader("👥 Manage Guests")
    with st.form("guest_form"):
        name = st.text_input("Guest Name")
        phone = st.text_input("Phone Number")
        room_id = st.text_input("Room ID")
        check_in = st.date_input("Check-in Date", datetime.now())
        check_out = st.date_input("Check-out Date")
        submitted = st.form_submit_button("Add / Update Guest")

        if submitted:
            guest = {
                "name": name,
                "phone": phone,
                "room": room_id,
                "check_in": check_in.strftime("%Y-%m-%d"),
                "check_out": check_out.strftime("%Y-%m-%d")
            }
            st.session_state.guests.append(guest)
            st.success(f"Guest {name} added!")

    if st.session_state.guests:
        df = pd.DataFrame(st.session_state.guests)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No guests added yet.")

# ====== CUSTOMERS ======
elif menu == "Customers":
    st.subheader("👤 Customer Records")
    with st.form("cust_form"):
        name = st.text_input("Customer Name")
        room_id = st.text_input("Room ID")
        phone = st.text_input("Phone Number")
        check_in_time = st.time_input("Check-in Time", datetime.now().time())
        id_type = st.selectbox("ID Type", ["Aadhar Card", "Passport", "Driving License", "Voter ID"])
        id_number = st.text_input("ID Number")
        submitted = st.form_submit_button("Add / Update Customer")

        if submitted:
            customer = {
                "name": name,
                "room": room_id,
                "phone": phone,
                "check_in_time": check_in_time.strftime("%H:%M"),
                "id_type": id_type,
                "id_number": id_number
            }
            st.session_state.customers.append(customer)
            st.success(f"Customer {name} added!")

    if st.session_state.customers:
        df = pd.DataFrame(st.session_state.customers)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No customers added yet.")

# ====== SETTINGS ======
elif menu == "Settings":
    st.subheader("⚙️ Settings")
    st.write("In the future, you can add:")
    st.markdown("""
    - Admin login system  
    - Data export to CSV or Firebase  
    - Cloud storage integration  
    """)

