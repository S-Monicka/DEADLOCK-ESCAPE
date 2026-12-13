
import streamlit as st
from pathlib import Path
import base64
import time
import math


# ============================================================
# DEADLOCK ESCAPE
# SURVIVAL GAME - USER INTERFACE
# Emergency / Red Alert Theme
# ============================================================


# ------------------------------------------------------------
# 1. PROJECT PATHS AND GAME DATA
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
BACKGROUND_DIR = BASE_DIR / "assets" / "backgrounds"

RESOURCE_NAMES = ["CPU", "Memory", "Devices"]

PROCESS_DATA = {
    "P0": {
        "name": "Navigation",
        "allocation": [0, 1, 0],
        "maximum": [7, 5, 3]
    },
    "P1": {
        "name": "Oxygen Control",
        "allocation": [2, 0, 0],
        "maximum": [3, 2, 2]
    },
    "P2": {
        "name": "Engine",
        "allocation": [3, 0, 2],
        "maximum": [9, 0, 2]
    },
    "P3": {
        "name": "Communication",
        "allocation": [2, 1, 1],
        "maximum": [2, 2, 2]
    },
    "P4": {
        "name": "Life Support",
        "allocation": [0, 0, 2],
        "maximum": [4, 3, 3]
    }
}

INITIAL_AVAILABLE = [3, 3, 2]


# ------------------------------------------------------------
# 2. SPACESHIP INTERIOR BACKGROUND
# ------------------------------------------------------------

def load_survival_background():

    possible_images = [
        "cockpit_main.png",
        "survival_background.png",
        "emergency_background.png",
        "crash_background.png",
        "spaceship_crash.png"
    ]

    for filename in possible_images:

        image_path = BACKGROUND_DIR / filename

        if image_path.exists():

            try:
                image_bytes = image_path.read_bytes()
                encoded_image = base64.b64encode(
                    image_bytes
                ).decode()

                extension = image_path.suffix.lower()

                image_type = (
                    "image/jpeg"
                    if extension in [".jpg", ".jpeg"]
                    else "image/png"
                )

                return (
                    f"data:{image_type};base64,{encoded_image}"
                )

            except Exception:
                pass

    return None

# ------------------------------------------------------------
# 3. INITIALIZE GAME SESSION
# ------------------------------------------------------------

def initialize_game_state():

    if "survival_started" not in st.session_state:
        st.session_state.survival_started = False

    if "survival_available" not in st.session_state:
        st.session_state.survival_available = INITIAL_AVAILABLE.copy()

    if "survival_allocation" not in st.session_state:
        st.session_state.survival_allocation = [
            PROCESS_DATA[pid]["allocation"].copy()
            for pid in PROCESS_DATA
        ]

    if "survival_maximum" not in st.session_state:
        st.session_state.survival_maximum = [
            PROCESS_DATA[pid]["maximum"].copy()
            for pid in PROCESS_DATA
        ]

    if "survival_completed" not in st.session_state:
        st.session_state.survival_completed = [
            False, False, False, False, False
        ]

    if "survival_selected_process" not in st.session_state:
        st.session_state.survival_selected_process = 0

    if "survival_time_left" not in st.session_state:
        st.session_state.survival_time_left = 420

    if "survival_timer_deadline" not in st.session_state:
        st.session_state.survival_timer_deadline = None

    if "survival_outcome" not in st.session_state:
        st.session_state.survival_outcome = None

    if "survival_stability" not in st.session_state:
        st.session_state.survival_stability = 100

    if "survival_decision_history" not in st.session_state:
        st.session_state.survival_decision_history = []

    if "survival_mission_finished" not in st.session_state:
        st.session_state.survival_mission_finished = False


# ------------------------------------------------------------
# 4. EMERGENCY COCKPIT THEME
# ------------------------------------------------------------

def apply_survival_theme():

    background_image = load_survival_background()

    if background_image:

        background_style = f"""
            background-image:
                linear-gradient(
                    rgba(10, 5, 15, 0.72),
                    rgba(35, 5, 15, 0.78)
                ),
                url("{background_image}");

            background-size: 110% 110%;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        """

    else:

        background_style = """
            background:
                radial-gradient(
                    ellipse at center,
                    #3b1725 0%,
                    #171421 55%,
                    #080d19 100%
                );
        """

    st.markdown(
        f"""
        <style>

        /* =================================
           SPACESHIP COCKPIT BACKGROUND
        ================================= */

        .stApp {{
            {background_style}
            color: #F2F5FA;
            animation: cockpitMovement 30s ease-in-out infinite alternate;
        }}

        @keyframes cockpitMovement {{
            0% {{
                background-position: 48% 48%;
            }}
            100% {{
                background-position: 53% 52%;
            }}
        }}

        /* =================================
           RED EMERGENCY LIGHT EFFECT
        ================================= */

        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;

            background:
                radial-gradient(
                    ellipse at 10% 20%,
                    rgba(255, 25, 50, 0.15),
                    transparent 35%
                ),
                radial-gradient(
                    ellipse at 90% 80%,
                    rgba(255, 20, 45, 0.12),
                    transparent 35%
                );

            animation: emergencyPulse 5s ease-in-out infinite alternate;
        }}

        @keyframes emergencyPulse {{
            0% {{
                opacity: 0.35;
            }}
            100% {{
                opacity: 0.85;
            }}
        }}

        /* =================================
           MOVING COCKPIT SCAN LINE
        ================================= */

        .stApp::after {{
            content: "";
            position: fixed;
            top: -20%;
            left: 0;
            width: 100%;
            height: 2px;

            background: rgba(255, 65, 85, 0.18);
            box-shadow: 0 0 15px rgba(255, 50, 70, 0.25);

            pointer-events: none;
            z-index: 1;

            animation: scanMovement 12s linear infinite;
        }}

        @keyframes scanMovement {{
            0% {{
                top: -10%;
            }}
            100% {{
                top: 110%;
            }}
        }}

        /* =================================
           STREAMLIT CONTENT
        ================================= */

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        [data-testid="stMain"] {{
            background: transparent;
        }}

        .block-container {{
            position: relative;
            z-index: 2;
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1500px;
        }}

        /* =================================
           HEADINGS
        ================================= */

        h1, h2, h3, h4 {{
            color: #F5F7FA !important;
        }}

        p, label, span {{
            color: #E7EAF0;
        }}

        /* =================================
           MISSION TITLE
        ================================= */

        .mission-title {{
            text-align: center;
            padding: 25px 15px;
            border: 1px solid #FF4655;
            border-radius: 15px;

            background: linear-gradient(
                135deg,
                rgba(75, 12, 25, 0.94),
                rgba(20, 25, 42, 0.94)
            );

            box-shadow:
                0 0 18px rgba(255, 55, 75, 0.30),
                inset 0 0 18px rgba(255, 55, 75, 0.08);

            margin-bottom: 20px;
        }}

        .mission-title h1 {{
            color: #FF5968 !important;
            letter-spacing: 3px;
            font-size: 38px;
            margin-bottom: 5px;
            text-shadow: 0 0 15px rgba(255, 55, 75, 0.45);
        }}

        .mission-title p {{
            color: #D6DCE8;
            letter-spacing: 2px;
            font-size: 13px;
            margin-bottom: 0;
        }}

        /* =================================
           EMERGENCY ALERT
        ================================= */

        .alert-panel {{
            background: rgba(70, 12, 25, 0.88);
            border: 1px solid #FF4655;
            border-left: 6px solid #FF4655;
            padding: 18px;
            border-radius: 10px;
            box-shadow: 0 0 15px rgba(255, 50, 70, 0.15);
            margin: 12px 0 20px 0;
        }}

        .alert-panel h3 {{
            color: #FF5968 !important;
            margin-top: 0;
        }}

        /* =================================
           STATUS PANELS
        ================================= */

        .status-panel {{
            background: rgba(20, 30, 48, 0.94);
            border: 1px solid #D94A5A;
            border-radius: 13px;
            padding: 20px;
            text-align: center;
            min-height: 145px;
            box-shadow: 0 0 12px rgba(255, 50, 70, 0.10);
        }}

        .status-panel h4 {{
            color: #FF6876 !important;
            font-size: 15px;
            letter-spacing: 1px;
        }}

        .status-panel h1 {{
            color: #FFFFFF !important;
            font-size: 38px;
            margin: 8px 0;
        }}

        .status-panel p {{
            color: #C6CBD5;
            font-size: 13px;
        }}

        /* =================================
           RESOURCE PANELS
        ================================= */

        .resource-panel {{
            background: rgba(18, 35, 54, 0.96);
            border: 1px solid #D94A5A;
            border-radius: 12px;
            padding: 18px 8px;
            text-align: center;
            box-shadow: 0 0 12px rgba(255, 50, 70, 0.12);
        }}

        .resource-panel h3 {{
            color: #FF6574 !important;
            font-size: 19px;
        }}

        .resource-panel h1 {{
            color: #FFFFFF !important;
            font-size: 35px;
        }}

        .resource-panel p {{
            color: #C6CBD5;
            font-size: 12px;
        }}

        /* =================================
           PROCESS CARDS
        ================================= */

        .process-card {{
            background: linear-gradient(
                145deg,
                rgba(24, 35, 55, 0.98),
                rgba(55, 20, 34, 0.96)
            );

            border: 1px solid #D94A5A;
            border-radius: 12px;
            padding: 14px 6px;
            text-align: center;
            min-height: 150px;
            box-shadow: 0 0 10px rgba(255, 50, 70, 0.10);
        }}

        .process-card h2 {{
            color: #FF6472 !important;
            font-size: 24px;
        }}

        .process-card p {{
            color: #F0F2F6;
            font-size: 13px;
            font-weight: bold;
        }}

        .process-card .process-status {{
            font-size: 11px;
            letter-spacing: 0.5px;
        }}

        /* =================================
           BUTTONS
        ================================= */

        div.stButton > button {{
            background: linear-gradient(
                135deg,
                #A91F35,
                #E13D50
            );

            color: white;
            border: 1px solid #FF6876;
            border-radius: 9px;
            font-weight: bold;
            width: 100%;
            min-height: 42px;
            transition: 0.2s ease;
        }}

        div.stButton > button:hover {{
            background: linear-gradient(
                135deg,
                #D42A43,
                #FF5968
            );

            color: white;
            border: 1px solid #FF8993;
            box-shadow: 0 0 12px rgba(255, 60, 80, 0.35);
        }}

        [data-testid="stCode"] {{
            background: rgba(14, 25, 40, 0.95);
            border: 1px solid #A83D50;
            border-radius: 8px;
        }}

        hr {{
            border-color: rgba(255, 85, 100, 0.35);
        }}

        [data-testid="stMetricLabel"] p {{
            color: #F1DCE0 !important;
        }}

        [data-testid="stMetricValue"] {{
            color: #FF6876 !important;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

# ------------------------------------------------------------
# 5. REUSABLE MISSION TITLE
# ------------------------------------------------------------

def show_mission_title():

    st.markdown(
        """
        <div class="mission-title">
            <h1>🚀 DEADLOCK ESCAPE</h1>
            <p>SURVIVAL MODE // EMERGENCY CONTROL DECK</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# 6. MISSION BRIEFING
# ------------------------------------------------------------

def show_mission_briefing():

    show_mission_title()

    # Keep all briefing text inside explicit HTML paragraph elements.
    # This prevents Streamlit's Markdown parser from displaying the HTML
    # tags or interpreting the alert content as a code-like block.
    st.markdown(
        """
        <div class="alert-panel">
            <h3>⚠️ CRITICAL EMERGENCY ALERT</h3>
            <p>A severe disturbance has damaged your spaceship.</p>
            <p>Five critical systems are no longer functioning properly.</p>
            <p>Resource availability is limited. An incorrect decision could cause a complete system failure.</p>
            <p><strong>COMMANDER, THE SHIP NEEDS YOU.</strong></p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("🎯 MISSION OBJECTIVES")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - 🔍 Inspect all five spaceship systems.
        - ⚙️ Select processes that can safely execute.
        - 📦 Manage CPU, Memory and Devices.
        """)

    with col2:
        st.markdown("""
        - 🚨 Respond correctly to the emergency request.
        - ❤️ Maintain ship stability.
        - 🚀 Restore all five systems before time runs out.
        """)

    st.markdown("---")

    st.warning(
        "WARNING: Resource allocation decisions directly affect "
        "the survival of the spaceship."
    )

    if st.button("🚀 START SURVIVAL MISSION", key="start_survival"):

        # Start the seven-minute countdown only after this button is clicked.
        st.session_state.survival_started = True
        st.session_state.survival_time_left = 7 * 60
        st.session_state.survival_timer_deadline = time.monotonic() + (7 * 60)
        st.session_state.survival_mission_finished = False
        st.session_state.survival_outcome = None
        st.rerun()


# ------------------------------------------------------------
# 7. SHIP STATUS
# ------------------------------------------------------------

@st.fragment(run_every="1s")
def show_ship_status():

    # The deadline-based calculation prevents the timer from drifting when
    # Streamlit reruns after Inspect, Execute, or other button interactions.
    if (
        st.session_state.survival_started
        and not st.session_state.survival_mission_finished
    ):
        deadline = st.session_state.survival_timer_deadline

        if deadline is not None:
            remaining = max(0, math.ceil(deadline - time.monotonic()))
            st.session_state.survival_time_left = remaining

            if remaining <= 0:
                st.session_state.survival_time_left = 0
                st.session_state.survival_mission_finished = True
                st.session_state.survival_outcome = "time_up"
                st.rerun()

    st.subheader("🛰️ SHIP STATUS")

    time_left = st.session_state.survival_time_left
    stability = st.session_state.survival_stability

    minutes = time_left // 60
    seconds = time_left % 60

    time_display = f"{minutes:02d}:{seconds:02d}"

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            f"""
            <div class="status-panel">
                <h4>⏳ TIME LEFT</h4>
                <h1>{time_display}</h1>
                <p>Mission countdown</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        stability_color = (
            "#7CFFB2" if stability > 50
            else "#FFD166" if stability > 25
            else "#FF4655"
        )

        st.markdown(
            f"""
            <div class="status-panel">
                <h4>❤️ SHIP STABILITY</h4>
                <h1 style="color:{stability_color} !important;">
                    {stability}%
                </h1>
                <p>Spaceship condition</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ------------------------------------------------------------
# 8. AVAILABLE RESOURCES
# ------------------------------------------------------------

def show_resource_inventory():

    st.subheader("📦 AVAILABLE RESOURCES")

    available = st.session_state.survival_available

    resource_icons = ["💻", "🧠", "⚙️"]

    columns = st.columns(3)

    for i, column in enumerate(columns):

        with column:

            st.markdown(
                f"""
                <div class="resource-panel">
                    <h3>{resource_icons[i]} {RESOURCE_NAMES[i].upper()}</h3>
                    <h1>{available[i]}</h1>
                    <p>Available Units</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# ------------------------------------------------------------
# 9. PROCESS CARDS
# ------------------------------------------------------------

def show_process_cards():

    st.subheader("🛠️ SPACESHIP SYSTEMS")

    completed = st.session_state.survival_completed
    selected_process = st.session_state.survival_selected_process

    columns = st.columns(5)

    for i, column in enumerate(columns):

        pid = f"P{i}"
        process_name = PROCESS_DATA[pid]["name"]

        with column:

            if completed[i]:

                status = "🟢 COMPLETED"
                status_color = "#7CFFB2"

            elif i == selected_process:

                status = "🔴 SELECTED"
                status_color = "#FF6876"

            else:

                status = "🟠 WAITING"
                status_color = "#FFD166"

            st.markdown(
                f"""
                <div class="process-card">
                    <h2>{pid}</h2>
                    <p>{process_name}</p>
                    <p class="process-status"
                       style="color:{status_color};">
                        {status}
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "🔍 INSPECT",
                key=f"inspect_{pid}",
                disabled=completed[i]
            ):

                st.session_state.survival_selected_process = i
                st.rerun()


# ------------------------------------------------------------
# 10. PROCESS DETAILS
# ------------------------------------------------------------

def show_process_details():

    selected = st.session_state.survival_selected_process

    pid = f"P{selected}"
    process_name = PROCESS_DATA[pid]["name"]

    allocation = st.session_state.survival_allocation[selected]
    maximum = st.session_state.survival_maximum[selected]

    need = [
        maximum[j] - allocation[j]
        for j in range(len(maximum))
    ]

    st.markdown("---")
    st.header("🔍 PROCESS DETAILS")

    st.markdown(
        f"""
        <div class="alert-panel">
            <h3>{pid} — {process_name}</h3>
            <p>Inspect the resource requirements before execution.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📦 Allocation")
        st.code(str(allocation))

    with col2:
        st.subheader("🎯 Maximum")
        st.code(str(maximum))

    with col3:
        st.subheader("⚡ Need")
        st.code(str(need))

    st.caption(
        "Resource order: CPU, Memory, Devices"
    )

    if st.session_state.survival_completed[selected]:

        st.success("This system has already been restored.")

    else:

        st.info(
            "Check whether the system's remaining Need can be "
            "satisfied by the currently Available resources."
        )


# ------------------------------------------------------------
# 11. MISSION CONTROL
# ------------------------------------------------------------

def show_mission_control():

    selected = st.session_state.survival_selected_process

    pid = f"P{selected}"
    process_name = PROCESS_DATA[pid]["name"]

    st.markdown("---")

    st.markdown(
        """
        <div class="alert-panel">
            <h3>⚡ MISSION CONTROL</h3>
            <p>
                Commander, review your selected system and
                decide whether it is ready for execution.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        f"**Selected System:** {pid} — {process_name}"
    )

    execute_clicked = st.button(
        "🚀 EXECUTE SELECTED PROCESS",
        key="execute_survival_process",
        disabled=(
            st.session_state.survival_completed[selected]
            or st.session_state.survival_mission_finished
        )
    )

    return execute_clicked


# ------------------------------------------------------------
# 12. MAIN SURVIVAL UI FUNCTION
# ------------------------------------------------------------

def show_survival_ui():

    initialize_game_state()
    apply_survival_theme()

    if not st.session_state.survival_started:

        show_mission_briefing()

        return {
            "started": st.session_state.survival_started,
            "selected_process": None,
            "execute_clicked": False,
            "mission_finished": st.session_state.survival_mission_finished,
            "outcome": st.session_state.survival_outcome
        }

    show_mission_title()

    st.markdown(
        """
        <div class="alert-panel">
            <h3>🚨 RED ALERT — SHIP SYSTEMS DAMAGED</h3>
            <p>
                Restore the critical systems and prevent
                a complete spaceship failure.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    show_ship_status()

    if st.session_state.survival_mission_finished:
        if st.session_state.survival_outcome == "time_up":
            st.error(
                "⏰ TIME EXPIRED — The seven-minute mission window has ended. "
                "The spaceship could not be fully restored."
            )
        else:
            st.warning("This mission has already ended.")

        return {
            "started": st.session_state.survival_started,
            "selected_process": st.session_state.survival_selected_process,
            "execute_clicked": False,
            "mission_finished": True,
            "outcome": st.session_state.survival_outcome
        }

    st.markdown("---")

    show_resource_inventory()

    st.markdown("---")

    show_process_cards()

    st.markdown("---")

    show_process_details()

    st.markdown("---")

    execute_clicked = show_mission_control()

    st.markdown("---")

    st.caption(
        "DEADLOCK ESCAPE | SURVIVAL MODE | "
        "SYSTEM COMMANDER CONTROL INTERFACE"
    )

    return {
        "started": st.session_state.survival_started,
        "selected_process": st.session_state.survival_selected_process,
        "execute_clicked": execute_clicked,
        "mission_finished": st.session_state.survival_mission_finished,
        "outcome": st.session_state.survival_outcome
    }


# ------------------------------------------------------------
# 13. DIRECT TESTING
# ------------------------------------------------------------

if __name__ == "__main__":

    st.set_page_config(
        page_title="DEADLOCK ESCAPE - SURVIVAL",
        page_icon="🚀",
        layout="wide"
    )

    show_survival_ui()
