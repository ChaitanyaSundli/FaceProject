import streamlit as st
from database import init_db, add_user, get_users, get_today_attendance, get_alerts

init_db()
st.set_page_config(page_title="Facial Recognition Attendance", layout="wide")
st.title("Facial Recognition Attendance System (Anti-Cheating)")

st.info("Use terminal commands to run camera modules: `python face_capture.py`, `python train_model.py`, `python recognition.py`, `python anti_cheat.py`.")

with st.sidebar:
    st.header("Register User")
    code = st.text_input("User Code", placeholder="e.g. 1000019247")
    name = st.text_input("Name")
    if st.button("Add User"):
        try:
            add_user(code.strip(), name.strip())
            st.success("User added successfully")
        except Exception as e:
            st.error(f"Failed: {e}")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Registered Users")
    users = get_users()
    st.dataframe(users, use_container_width=True)

    st.subheader("Today's Attendance")
    att = get_today_attendance()
    st.dataframe(att, use_container_width=True)

with col2:
    st.subheader("Recent Anti-Cheat Alerts")
    alerts = get_alerts(25)
    st.dataframe(alerts, use_container_width=True)

st.caption("Tip: Export CSV/Excel using `python reports.py`.")
