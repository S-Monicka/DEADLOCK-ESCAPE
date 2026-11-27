
import streamlit as st

st.set_page_config(
    page_title="DEADLOCK ESCAPE",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 DEADLOCK ESCAPE")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Home",
        "Learning Simulation",
        "Survival Game"
    ]
)

if page == "Home":
    st.header("Welcome to DEADLOCK ESCAPE")
    st.write(
        "Learn deadlock avoidance and save your spaceship "
        "through strategic resource allocation."
    )

elif page == "Learning Simulation":
    st.info("Learning Simulation is under development.")

elif page == "Survival Game":
    st.info("Survival Game is under development.")
