import streamlit as st
from db import init_db
from auth import login_page, register_page
from face import face_app

st.set_page_config(page_title="Face Detection System", layout="wide")

def add_custom_css():
    st.markdown("""
        <style>
            /* Background */
            .stApp {
                background: linear-gradient(135deg, #1f1c2c, #928dab);
                color: white;
            }

            /* Sidebar */
            section[data-testid="stSidebar"] {
                background-color: #1e1e1e;
                border-right: 2px solid #333;
            }
            .css-1lcbmhc, .css-1fv8s86 {
                color: white !important;
            }

            /* Buttons */
            .stButton>button {
                background-color: #4B79A1;
                color: white;
                border-radius: 10px;
                font-size: 16px;
                padding: 0.6em 1.5em;
            }
            .stButton>button:hover {
                background-color: #283E51;
            }

            /* Headers */
            h1, h2, h3, h4 {
                color: #F5F5F5;
                text-shadow: 1px 1px 2px black;
            }

            .log-card {
                padding: 15px;
                background-color: rgba(0,0,0,0.3);
                border-radius: 10px;
                margin-bottom: 10px;
                border: 1px solid rgba(255,255,255,0.2);
            }
        </style>
    """, unsafe_allow_html=True)
add_custom_css()

# Initialize DB
init_db()

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# Sidebar menu
menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

if not st.session_state["logged_in"]:
    if choice == "Login":
        login_page()
    else:
        register_page()
else:
    st.sidebar.success(f"Welcome, {st.session_state['username']}")

    face_app()

