
import streamlit as st

# PAGE SETTINGS
st.set_page_config(
    page_title="DEADLOCK ESCAPE",
    page_icon="🚀",
    layout="wide"
)

# INITIAL GAME DATA
processes = {
    "P0": {
        "name": "Navigation",
        "allocation": [1, 0, 1],
        "maximum": [5, 3, 2],
        "need": [4, 3, 1]
    },
    "P1": {
        "name": "Oxygen Control",
        "allocation": [1, 1, 0],
        "maximum": [2, 2, 1],
        "need": [1, 1, 1]
    },
    "P2": {
        "name": "Engine",
        "allocation": [2, 0, 1],
        "maximum": [4, 1, 2],
        "need": [2, 1, 1]
    },
    "P3": {
        "name": "Communication",
        "allocation": [0, 1, 1],
        "maximum": [1, 2, 2],
        "need": [1, 1, 1]
    },
    "P4": {
        "name": "Life Support",
        "allocation": [1, 0, 0],
        "maximum": [3, 2, 1],
        "need": [2, 2, 1]
    }
}

# SESSION STATE
if "started" not in st.session_state:
    st.session_state.started = False

if "selected_process" not in st.session_state:
    st.session_state.selected_process = "P0"

if "completed" not in st.session_state:
    st.session_state.completed = []

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #081525;
    color: white;
}
h1, h2, h3 , label {
    color: #EAF6FF;
}
div.stButton > button {
    background-color: #087EA4;
    color: white;
    border-radius: 10px;
    border: 1px solid #20C8E8;
    width: 100%;
}
div.stButton > button:hover {
    background-color: #105A78;
    color: white;
}
/* RESOURCE INVENTORY TEXT */
[data-testid="stMetricLabel"] p {
    color: #FFFFFF !important;
    font-weight: bold !important;
}

[data-testid="stMetricValue"] {
    color: #20C8E8 !important;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)


# MISSION BRIEFING
if not st.session_state.started:

    st.title("🚀 DEADLOCK ESCAPE")
    st.subheader("SPACESHIP SURVIVAL MISSION")

    st.markdown("---")

    st.markdown("""
    ### ⚠️ EMERGENCY ALERT

    A sudden disturbance has damaged your spaceship.

    Five critical systems are not functioning properly.

    You are the **SYSTEM COMMANDER**.

    Your mission is to restore all five systems
    and save the spaceship from complete failure.
    """)

    st.markdown("### 🎯 MISSION OBJECTIVES")

    st.write("🔹 Inspect all five spaceship processes.")
    st.write("🔹 Choose processes that can safely execute.")
    st.write("🔹 Manage CPU, Memory and Devices.")
    st.write("🔹 Complete the mission before time runs out.")

    st.markdown("---")

    if st.button("🚀 START MISSION"):
        st.session_state.started = True
        st.rerun()


# MAIN DASHBOARD
else:

    st.title("🚀 DEADLOCK ESCAPE")
    st.caption("SYSTEM COMMANDER | SURVIVAL DASHBOARD")

    st.markdown("---")

    
    
    # TIMER AND STABILITY
    st.subheader("🛰️ SHIP STATUS")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="background-color:#12334A;
        border:2px solid #20C8E8;
        border-radius:12px;padding:20px;">
            <h4 style="color:#20C8E8;">⏳ TIME LEFT</h4>
            <h1 style="color:#FFFFFF;">05:00</h1>
            <p style="color:#FFFFFF;">Mission countdown</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="background-color:#12334A;
        border:2px solid #20C8E8;
        border-radius:12px;padding:20px;">
            <h4 style="color:#20C8E8;">❤️ SHIP STABILITY</h4>
            <h1 style="color:#7CFFB2;">100%</h1>
            <p style="color:#FFFFFF;">Spaceship condition</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

         

    

    # RESOURCE INVENTORY
    st.subheader("📦 AVAILABLE RESOURCES")

    r1, r2, r3 = st.columns(3)

    with r1:
        st.markdown("""
        <div style="background:#12334A;
        border:2px solid #20C8E8;
        border-radius:12px;padding:20px;text-align:center;">
            <h3 style="color:#20C8E8;">💻 CPU</h3>
            <h1 style="color:white;">2</h1>
            <p style="color:white;">Available Units</p>
        </div>
        """, unsafe_allow_html=True)

    with r2:
        st.markdown("""
        <div style="background:#12334A;
        border:2px solid #20C8E8;
        border-radius:12px;padding:20px;text-align:center;">
            <h3 style="color:#20C8E8;">🧠 MEMORY</h3>
            <h1 style="color:white;">2</h1>
            <p style="color:white;">Available Units</p>
        </div>
        """, unsafe_allow_html=True)

    with r3:
        st.markdown("""
        <div style="background:#12334A;
        border:2px solid #20C8E8;
        border-radius:12px;padding:20px;text-align:center;">
            <h3 style="color:#20C8E8;">⚙️ DEVICES</h3>
            <h1 style="color:white;">2</h1>
            <p style="color:white;">Available Units</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")


    
    
    # PROCESS CARDS
    st.subheader("🛠️ SPACESHIP SYSTEMS")

    st.markdown("""
    <style>
    .process-card {
        background: linear-gradient(145deg, #102A43, #163B5C);
        border: 2px solid #20C8E8;
        border-radius: 12px;
        padding: 15px 8px;
        text-align: center;
        min-height: 160px;
    }
    </style>
    """, unsafe_allow_html=True)

    columns = st.columns(5)

    for i, (pid, data) in enumerate(processes.items()):
        with columns[i]:

            if pid in st.session_state.completed:
                status = "🟢 COMPLETED"
                status_color = "#7CFFB2"
            else:
                status = "🟠 WAITING"
                status_color = "#FFD166"

            st.markdown(f"""
            <div class="process-card">
                <h2 style="color:#20C8E8;">{pid}</h2>
                <p style="color:#FFFFFF;font-weight:bold;">
                    {data['name']}
                </p>
                <p style="color:{status_color};font-weight:bold;">
                    {status}
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🔍 INSPECT", key=pid):
                st.session_state.selected_process = pid
                st.rerun()

    st.markdown("---")


    
    # PROCESS DETAILS
    selected = st.session_state.selected_process
    details = processes[selected]

    st.markdown("---")
    st.header("🔍 PROCESS DETAILS")

    st.markdown(
        f"""
        <div style="
            background-color: #12334A;
            padding: 15px;
            border-radius: 10px;
            border-left: 5px solid #20C8E8;
        ">
            <h3 style="color: #FFFFFF; margin: 0;">
                {selected} – {details['name']}
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    d1, d2, d3 = st.columns(3)

    with d1:
        st.subheader("📦 Allocation")
        st.code(str(details["allocation"]))

    with d2:
        st.subheader("🎯 Maximum")
        st.code(str(details["maximum"]), language=None)


    with d3:
        st.subheader("⚡ Need")
        st.code(str(details["need"]), language=None)

    st.markdown("---")

    
    
    # EXECUTION
    st.markdown("---")

    st.markdown("""
    <div style="
        background-color: #12334A;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #20C8E8;
    ">
        <h2 style="color: #20C8E8; margin: 0;">
            ⚡ MISSION CONTROL
        </h2>
        <p style="color: white; margin-top: 10px;">
            Ready to execute the selected spaceship system?
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write(
        f"**Selected System:** {selected} – {details['name']}"
    )

    if st.button("🚀 EXECUTE SELECTED PROCESS"):

        if selected in st.session_state.completed:
            st.warning("This process is already completed.")

        else:
            st.success(
                f"Execution request received for "
                f"{selected} – {details['name']}!"
            )

    st.success("🟢 SYSTEM READY")
    st.info("📡 Mission feedback will appear here.")

    st.markdown("---")
    st.caption("DEADLOCK ESCAPE | SURVIVAL GAME")
