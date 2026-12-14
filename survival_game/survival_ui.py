
import streamlit as st
from pathlib import Path
import base64
import time
import math

from survival_game.process_decisions import handle_process_decision

from survival_game.game_events_results import (
    create_game_state,
    start_game,
    get_time_left,
    update_game_status,
    record_process_result,
    trigger_emergency,
    evaluate_emergency_request,
    handle_emergency_decision,
    complete_mission,
    show_result_screen,
    TIME_LIMIT,
    EMERGENCY_REQUEST
)


# ============================================================
# DEADLOCK ESCAPE - SURVIVAL UI
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
BACKGROUND_DIR = BASE_DIR / "assets" / "backgrounds"
SOUNDS_DIR = BASE_DIR / "assets" / "sounds"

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
# SOUND EFFECTS
# ------------------------------------------------------------

SOUND_FILES = {
    "correct": SOUNDS_DIR / "correct sound.mp3",
    "error": SOUNDS_DIR / "error sound.mp3",
    "crash": SOUNDS_DIR / "crashing sound.mp3"
}


def play_game_sound(sound_type):
    """Queue a sound so it is not removed by the following Streamlit rerun."""

    if sound_type not in SOUND_FILES:
        return

    sound_path = SOUND_FILES[sound_type]

    if not sound_path.is_file():
        st.warning(f"Sound file not found: {sound_path}")
        return

    st.session_state.pending_game_sound = sound_type


def render_pending_game_sound():
    """Render the queued sound on the next page run."""

    sound_type = st.session_state.get("pending_game_sound")

    if not sound_type:
        return

    sound_path = SOUND_FILES.get(sound_type)
    st.session_state.pending_game_sound = None

    if sound_path is None or not sound_path.is_file():
        return

    try:
        audio_bytes = sound_path.read_bytes()
        st.audio(audio_bytes, format="audio/mpeg", autoplay=True)
    except Exception as error:
        st.warning(f"Unable to play {sound_type} sound: {error}")


# ------------------------------------------------------------
# 1. RESET MISSION
# ------------------------------------------------------------

def reset_mission():

    st.session_state.survival_started = False

    st.session_state.survival_available = INITIAL_AVAILABLE.copy()

    st.session_state.survival_allocation = [
        PROCESS_DATA[pid]["allocation"].copy()
        for pid in PROCESS_DATA
    ]

    st.session_state.survival_maximum = [
        PROCESS_DATA[pid]["maximum"].copy()
        for pid in PROCESS_DATA
    ]

    st.session_state.survival_completed = [
        False, False, False, False, False
    ]

    st.session_state.survival_selected_process = 0

    st.session_state.survival_time_left = TIME_LIMIT
    st.session_state.survival_timer_deadline = None

    st.session_state.survival_outcome = None
    st.session_state.survival_stability = 100

    st.session_state.survival_mission_finished = False

    st.session_state.survival_last_feedback = ""
    st.session_state.survival_last_feedback_success = False

    st.session_state.survival_emergency_pending = False
    st.session_state.survival_emergency_triggered = False
    st.session_state.survival_emergency_resolved = False

    st.session_state.survival_game_state = create_game_state()

    st.session_state.survival_decision_history = []
    st.session_state.survival_crash_sound_played = False
    st.session_state.pending_game_sound = None


# ------------------------------------------------------------
# 2. INITIALIZE SESSION
# ------------------------------------------------------------

def initialize_game_state():

    if "survival_started" not in st.session_state:
        reset_mission()


# ------------------------------------------------------------
# 3. BACKGROUND IMAGE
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

                return f"data:{image_type};base64,{encoded_image}"

            except Exception:
                pass

    return None


# ------------------------------------------------------------
# 4. COCKPIT THEME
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
            background-size: cover;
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

        .stApp {{
            {background_style}
            color: #F2F5FA;
        }}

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

        h1, h2, h3, h4 {{
            color: #F5F7FA !important;
        }}

        p, label, span {{
            color: #E7EAF0;
        }}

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
            box-shadow: 0 0 18px rgba(255, 55, 75, 0.30);
            margin-bottom: 20px;
        }}

        .mission-title h1 {{
            color: #FF5968 !important;
            letter-spacing: 3px;
            font-size: 38px;
        }}

        .mission-title p {{
            color: #D6DCE8;
            letter-spacing: 2px;
            font-size: 13px;
        }}

        .alert-panel {{
            background: rgba(70, 12, 25, 0.88);
            border: 1px solid #FF4655;
            border-left: 6px solid #FF4655;
            padding: 18px;
            border-radius: 10px;
            margin: 12px 0 20px 0;
        }}

        .alert-panel h3 {{
            color: #FF5968 !important;
        }}

        .status-panel {{
            background: rgba(20, 30, 48, 0.94);
            border: 1px solid #D94A5A;
            border-radius: 13px;
            padding: 20px;
            text-align: center;
            min-height: 145px;
        }}

        .status-panel h4 {{
            color: #FF6876 !important;
            font-size: 15px;
        }}

        .status-panel h1 {{
            color: #FFFFFF !important;
            font-size: 38px;
        }}

        .resource-panel {{
            background: rgba(18, 35, 54, 0.96);
            border: 1px solid #D94A5A;
            border-radius: 12px;
            padding: 18px 8px;
            text-align: center;
        }}

        .resource-panel h3 {{
            color: #FF6574 !important;
            font-size: 19px;
        }}

        .resource-panel h1 {{
            color: #FFFFFF !important;
            font-size: 35px;
        }}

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

        div.stButton > button {{
            background: linear-gradient(135deg, #A91F35, #E13D50);
            color: white;
            border: 1px solid #FF6876;
            border-radius: 9px;
            font-weight: bold;
            width: 100%;
            min-height: 42px;
        }}

        div.stButton > button:hover {{
            background: linear-gradient(135deg, #D42A43, #FF5968);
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

        </style>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# 5. TITLE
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

    # Play the spaceship crash sound at the opening Emergency Alert screen.
    # The sound is played once per page render while the briefing is displayed.
    if not st.session_state.get("survival_crash_sound_played", False):
        play_game_sound("crash")
        st.session_state.survival_crash_sound_played = True

    st.markdown(
        """
        <div class="alert-panel">
            <h3>⚠️ CRITICAL EMERGENCY ALERT</h3>
            <p>A severe disturbance has damaged your spaceship.</p>
            <p>Five critical systems are no longer functioning properly.</p>
            <p>Resource availability is limited.</p>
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
        - 🚨 Respond to the emergency resource request.
        - ❤️ Maintain ship stability.
        - 🚀 Restore all five systems before time runs out.
        """)

    st.warning(
        "WARNING: Resource allocation decisions directly affect "
        "the survival of the spaceship."
    )

    if st.button("🚀 START SURVIVAL MISSION", key="start_survival"):

        reset_mission()

        st.session_state.survival_started = True

        game_state = st.session_state.survival_game_state
        start_game(game_state)

        st.session_state.survival_timer_deadline = (
            time.monotonic() + TIME_LIMIT
        )

        st.rerun()


# ------------------------------------------------------------
# 7. TIMER AND SHIP STATUS
# ------------------------------------------------------------

@st.fragment(run_every="1s")
def show_ship_status():

    if (
        st.session_state.survival_started
        and not st.session_state.survival_mission_finished
    ):

        deadline = st.session_state.survival_timer_deadline

        if deadline is not None:

            remaining = max(
                0,
                math.ceil(deadline - time.monotonic())
            )

            st.session_state.survival_time_left = remaining

            if remaining <= 0:

                st.session_state.survival_mission_finished = True
                st.session_state.survival_outcome = "time_up"

                game_state = st.session_state.survival_game_state
                game_state["status"] = "FAILED"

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
# 8. RESOURCE INVENTORY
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
                    <p style="color:{status_color};">{status}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "🔍 INSPECT",
                key=f"inspect_{pid}",
                disabled=(
                    completed[i]
                    or st.session_state.survival_emergency_pending
                    or st.session_state.survival_mission_finished
                )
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

    st.caption("Resource order: CPU, Memory, Devices")

    if st.session_state.survival_completed[selected]:
        st.success("This system has already been restored.")

    else:
        st.info(
            "Inspect the resource requirements and allocate resources "
            "only when the process can complete safely."
        )


# ------------------------------------------------------------
# 11. PROCESS SAFETY EVALUATION
# ------------------------------------------------------------

def is_process_safe_to_accept(
    process_id,
    available,
    allocation,
    maximum,
    completed
):

    if process_id < 0 or process_id >= len(allocation):
        return False

    if completed[process_id]:
        return False

    need = [
        maximum[process_id][j] - allocation[process_id][j]
        for j in range(len(available))
    ]

    # The selected process must have enough resources to complete.
    if any(
        need[j] > available[j]
        for j in range(len(available))
    ):
        return False

    # Use temporary copies for the safety check.
    work = available.copy()
    finished = completed.copy()

    # Complete the selected process and release its allocation.
    for j in range(len(work)):
        work[j] += allocation[process_id][j]

    finished[process_id] = True

    # Check whether all remaining processes can finish.
    while not all(finished):

        found = False

        for i in range(len(allocation)):

            if finished[i]:
                continue

            process_need = [
                maximum[i][j] - allocation[i][j]
                for j in range(len(work))
            ]

            can_finish = all(
                process_need[j] <= work[j]
                for j in range(len(work))
            )

            if can_finish:

                for j in range(len(work)):
                    work[j] += allocation[i][j]

                finished[i] = True
                found = True

        if not found:
            return False

    return True


# ------------------------------------------------------------
# 12. EMERGENCY EVENT UI
# ------------------------------------------------------------

def show_emergency_event():

    st.markdown("---")

    st.markdown(
        """
        <div class="alert-panel">
            <h3>🚨 EMERGENCY RESOURCE REQUEST</h3>
            <p>
                Navigation (P0) is requesting additional resources.
                Evaluate the current resource situation before responding.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("**Process:** P0 — Navigation")
    st.write(f"**Emergency Request:** {EMERGENCY_REQUEST}")
    st.write("**Resource Order:** CPU, Memory, Devices")

    # Display the latest Available values.
    # These values are read directly from the updated game state.
    st.markdown("---")
    st.subheader("📦 CURRENT AVAILABLE RESOURCES")

    show_resource_inventory()

    available = st.session_state.survival_available
    allocation = st.session_state.survival_allocation
    maximum = st.session_state.survival_maximum
    completed = st.session_state.survival_completed

    # Internal safety check only.
    # The Safety Evaluation section is intentionally not displayed.
    request_is_safe, safe_sequence = evaluate_emergency_request(
        available,
        allocation,
        maximum,
        completed
    )

    st.markdown("---")

    st.warning(
        "Commander: Choose whether to approve or reject "
        "the emergency resource request."
    )

    col1, col2 = st.columns(2)

    with col1:

        accept_clicked = st.button(
            "✅ ACCEPT EMERGENCY REQUEST",
            key="accept_emergency",
            use_container_width=True
        )

    with col2:

        reject_clicked = st.button(
            "❌ REJECT EMERGENCY REQUEST",
            key="reject_emergency",
            use_container_width=True
        )

    if accept_clicked:

        game_state = st.session_state.survival_game_state

        handle_emergency_decision(
            game_state,
            "ACCEPT",
            request_is_safe
        )

        st.session_state.survival_emergency_pending = False
        st.session_state.survival_emergency_resolved = True

        st.session_state.survival_stability = (
            game_state["stability"]
        )

        if game_state["status"] == "FAILED":

            st.session_state.survival_mission_finished = True
            st.session_state.survival_outcome = "critical_failure"

        else:

            st.session_state.survival_last_feedback = (
                "EMERGENCY REQUEST ACCEPTED — "
                "The request was evaluated successfully."
            )

            st.session_state.survival_last_feedback_success = True

        st.rerun()

    if reject_clicked:

        game_state = st.session_state.survival_game_state

        handle_emergency_decision(
            game_state,
            "REJECT",
            request_is_safe
        )

        st.session_state.survival_emergency_pending = False
        st.session_state.survival_emergency_resolved = True

        st.session_state.survival_stability = (
            game_state["stability"]
        )

        if game_state["status"] == "FAILED":

            st.session_state.survival_mission_finished = True
            st.session_state.survival_outcome = "failed"

        else:

            st.session_state.survival_last_feedback = (
                "EMERGENCY REQUEST REJECTED — "
                "The decision has been recorded."
            )

            st.session_state.survival_last_feedback_success = True

        st.rerun()


# ------------------------------------------------------------
# 13. MISSION CONTROL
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
                Commander, allocate the required resources
                to restore the selected spaceship system.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(f"**Selected System:** {pid} — {process_name}")

    disabled = (
        st.session_state.survival_completed[selected]
        or st.session_state.survival_mission_finished
        or st.session_state.survival_emergency_pending
    )

    allocate_clicked = st.button(
        "⚙️ ALLOCATE RESOURCE",
        key="allocate_survival_process",
        disabled=disabled,
        use_container_width=True
    )

    if allocate_clicked:
        return True

    return False


# ------------------------------------------------------------
# 14. PROCESS DECISION INTEGRATION
# ------------------------------------------------------------

def execute_selected_process():

    selected_process = st.session_state.survival_selected_process

    pid = f"P{selected_process}"
    process_name = PROCESS_DATA[pid]["name"]

    available = st.session_state.survival_available
    allocation = st.session_state.survival_allocation
    maximum = st.session_state.survival_maximum
    completed = st.session_state.survival_completed

    game_state = st.session_state.survival_game_state

    # Determine whether this process can safely execute.
    process_is_safe = is_process_safe_to_accept(
        selected_process,
        available,
        allocation,
        maximum,
        completed
    )

    # An unsafe allocation is an incorrect decision.
    if not process_is_safe:

        play_game_sound("error")

        record_process_result(
            game_state,
            process_name,
            False
        )

        st.session_state.survival_last_feedback = (
            f"INCORRECT ALLOCATION — {pid} cannot safely execute. "
            "Penalty: -25 points, -5 stability and -10 seconds."
        )

        st.session_state.survival_last_feedback_success = False

        st.session_state.survival_stability = game_state["stability"]

        # Synchronize the visible countdown with the penalty.
        if st.session_state.survival_timer_deadline is not None:
            st.session_state.survival_timer_deadline -= 10

        if game_state["status"] == "FAILED":

            st.session_state.survival_mission_finished = True
            st.session_state.survival_outcome = "failed"

        return

    # Correct process decision.
    record_process_result(
        game_state,
        process_name,
        True
    )

    st.session_state.survival_stability = game_state["stability"]

    # Execute the process through the existing process module.
    success, new_available, new_allocation, new_completed, message = (
        handle_process_decision(
            selected_process,
            available,
            allocation,
            maximum,
            completed
        )
    )

    if not success:

        st.session_state.survival_last_feedback = (
            "The system could not complete the requested operation."
        )

        st.session_state.survival_last_feedback_success = False

        return

    # Play the success sound only after the process has executed successfully.
    play_game_sound("correct")

    # Update the actual game state only after successful execution.
    st.session_state.survival_available = new_available
    st.session_state.survival_allocation = new_allocation
    st.session_state.survival_completed = new_completed

    st.session_state.survival_last_feedback = (
        f"CORRECT ALLOCATION — {pid} ({process_name}) "
        "has been restored. Allocated resources have been released. "
        "+100 POINTS"
    )

    st.session_state.survival_last_feedback_success = True

    # Trigger the emergency only once after P1 or P3 completes.
    if pid in ("P1", "P3"):

        if not st.session_state.survival_emergency_triggered:

            trigger_emergency(game_state)

            st.session_state.survival_emergency_triggered = True
            st.session_state.survival_emergency_pending = True

    # Complete the mission after all five processes finish.
    if all(new_completed):

        complete_mission(game_state)

        st.session_state.survival_mission_finished = True
        st.session_state.survival_outcome = "success"
        st.session_state.survival_timer_deadline = None


# ------------------------------------------------------------
# 15. RESTART BUTTON
# ------------------------------------------------------------

def show_restart_button():

    st.markdown("---")

    if st.button(
        "🔄 RESTART MISSION",
        key="restart_survival_mission"
    ):

        reset_mission()
        st.rerun()


# ------------------------------------------------------------
# 16. MAIN SURVIVAL UI
# ------------------------------------------------------------

def show_survival_ui():

    initialize_game_state()
    apply_survival_theme()
    render_pending_game_sound()

    # Mission has not started.
    if not st.session_state.survival_started:

        show_mission_briefing()
        render_pending_game_sound()

        return {
            "started": False,
            "mission_finished": False,
            "outcome": None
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

    # Mission already finished.
    if st.session_state.survival_mission_finished:

        if st.session_state.survival_outcome == "success":

            st.success(
                "🚀 MISSION CLEARED — All five spaceship systems "
                "have been restored successfully!"
            )

        elif st.session_state.survival_outcome == "time_up":

            st.error(
                "⏰ TIME EXPIRED — The spaceship could not be restored "
                "within the mission time."
            )

        elif st.session_state.survival_outcome == "critical_failure":

            st.error(
                "🚨 CRITICAL FAILURE — An unsafe emergency request "
                "was approved. The spaceship has been lost."
            )

        else:

            st.error(
                "🚨 MISSION FAILED — Ship stability reached zero, "
                "the third mistake was made, or the mission failed."
            )

        show_result_screen(st.session_state.survival_game_state)
        show_restart_button()

        return {
            "started": True,
            "mission_finished": True,
            "outcome": st.session_state.survival_outcome
        }

    # Check game status.
    game_state = st.session_state.survival_game_state

    update_game_status(game_state)

    if game_state["status"] == "FAILED":

        st.session_state.survival_mission_finished = True
        st.session_state.survival_outcome = "failed"
        st.rerun()

    st.markdown("---")

    show_process_cards()

    # Emergency must be resolved before normal process execution.
    if st.session_state.survival_emergency_pending:

        show_emergency_event()

    else:

        show_resource_inventory()

        show_process_details()

        st.markdown("---")

        allocate_clicked = show_mission_control()

        if allocate_clicked:

            execute_selected_process()
            st.rerun()

    # Latest decision feedback.
    if st.session_state.survival_last_feedback:

        if st.session_state.survival_last_feedback_success:
            st.success(st.session_state.survival_last_feedback)
        else:
            st.warning(st.session_state.survival_last_feedback)

    st.markdown("---")

    st.caption(
        "DEADLOCK ESCAPE | SURVIVAL MODE | "
        "SYSTEM COMMANDER CONTROL INTERFACE"
    )

    return {
        "started": True,
        "selected_process": st.session_state.survival_selected_process,
        "mission_finished": st.session_state.survival_mission_finished,
        "outcome": st.session_state.survival_outcome
    }


# ------------------------------------------------------------
# 17. DIRECT TESTING
# ------------------------------------------------------------

if __name__ == "__main__":

    st.set_page_config(
        page_title="DEADLOCK ESCAPE - SURVIVAL",
        page_icon="🚀",
        layout="wide"
    )

    show_survival_ui()
