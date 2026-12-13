
import streamlit as st
from pathlib import Path
import base64


# =====================================================
# 1. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

CHARACTER_DIR = BASE_DIR / "assets" / "character"
BACKGROUND_DIR = BASE_DIR / "assets" / "backgrounds"


# =====================================================
# 2. ASSET LOADING FUNCTIONS
# =====================================================

def get_image_base64(image_path):

    if not image_path.exists():
        return None

    with open(image_path, "rb") as image_file:
        return base64.b64encode(
            image_file.read()
        ).decode()


def show_character(expression="talking"):

    image_path = CHARACTER_DIR / f"operater_{expression}.png"

    # Fallback images
    if not image_path.exists():
        image_path = CHARACTER_DIR / "operater_front.png"

    if image_path.exists():
        st.image(
            str(image_path),
            width=220
        )
    else:
        st.warning("Character image not found.")


def set_background(filename):

    image_path = BACKGROUND_DIR / filename
    encoded_image = get_image_base64(image_path)

    if encoded_image:

        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image:
                    linear-gradient(
                        rgba(5, 15, 30, 0.55),
                        rgba(5, 15, 30, 0.65)
                    ),
                    url("data:image/png;base64,{encoded_image}");

                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )


# =====================================================
# 3. MAIN LESSON FUNCTION
# =====================================================

def show_opening_and_concepts():

    # -------------------------------------------------
    # SCI-FI CONTROL ROOM DESIGN
    # -------------------------------------------------

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #071426,
            #102744,
            #091525
        );

        color: white;
    }

    .main-title {
        text-align: center;
        color: #61dfff;
        font-size: 38px;
        font-weight: bold;
        padding: 12px;
        letter-spacing: 2px;
    }

    .subtitle {
        text-align: center;
        color: #b5d9ed;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .controller {
        background: rgba(20, 46, 73, 0.95);
        border-left: 5px solid #42d9ff;
        border-radius: 12px;
        padding: 22px;
        margin: 18px 0;
        color: white;
        font-size: 17px;
        min-height: 150px;
    }

    .lesson-card {
        background: rgba(16, 36, 59, 0.95);
        border: 1px solid #28618a;
        border-radius: 14px;
        padding: 22px;
        margin-top: 15px;
        color: white;
    }

    .lesson-card h3 {
        color: #61dfff;
    }

    .screen-count {
        color: #9bc7e5;
        text-align: center;
        font-weight: bold;
    }

    </style>
    """, unsafe_allow_html=True)


    # =================================================
    # 4. LESSON SCREENS
    # =================================================

    screens = [

        {
            "title": "Welcome Aboard, Space Explorer!",
            "emoji": "🚀",

            "dialogue": (
                "Welcome aboard, Space Explorer! I'm your "
                "System Controller. Our spaceship has several "
                "important resources. Your mission is to understand "
                "how the Operating System manages them."
            ),

            "expression": "talking",
            "background": "cockpit_main.png",

            "explanation": [
                "An Operating System (OS) manages computer resources.",
                "It helps different programs work properly."
            ]
        },


        {
            "title": "Meet the Spaceship Resources",
            "emoji": "🖥️",

            "dialogue": (
                "Our spaceship depends on three important "
                "resources. Let's meet them!"
            ),

            "expression": "explaining",
            "background": "resource_panel.png",

            "explanation": [
                "CPU: The brain of the computer. It executes instructions and performs calculations.",

                "Memory (RAM): Temporarily stores data and instructions currently being used.",

                "I/O Devices: Help the computer receive input and produce output, such as keyboards, displays and communication devices."
            ]
        },


        {
            "title": "What Are Processes?",
            "emoji": "⚙️",

            "dialogue": (
                "Each department has a task to perform. In an "
                "operating system, these running tasks are called processes."
            ),

            "expression": "pointing",
            "background": "process_panel.png",

            "explanation": [
                "A process is a program that is currently being executed.",

                "P0 – Navigation",

                "P1 – Oxygen Control",

                "P2 – Engine",

                "P3 – Communication",

                "P4 – Life Support",

                "Each process may need resources to complete its work."
            ]
        },


        {
            "title": "Understanding Deadlock",
            "emoji": "⚠️",

            "dialogue": (
                "Warning! Two departments are waiting for resources "
                "held by each other. Neither can continue!"
            ),

            "expression": "worried",
            "background": "emergency_alert.png",

            "explanation": [
                "A deadlock occurs when two or more processes wait indefinitely for resources held by one another.",

                "P1 holds R1 and waits for R2.",

                "P2 holds R2 and waits for R1.",

                "P1 cannot continue until it gets R2.",

                "P2 cannot continue until it gets R1.",

                "Both processes are stuck waiting!"
            ]
        },


        {
            "title": "Introduction to Banker's Algorithm",
            "emoji": "🛡️",

            "dialogue": (
                "To prevent our spaceship from entering an unsafe "
                "resource-allocation state, we need a smart strategy. "
                "Introducing Banker's Algorithm!"
            ),

            "expression": "thinking",
            "background": "banker_panel.png",

            "explanation": [
                "Banker's Algorithm is a deadlock-avoidance algorithm.",

                "Available: Resources currently available.",

                "Allocation: Resources already assigned to processes.",

                "Maximum: Maximum resources each process may need.",

                "Need: Remaining resources required by each process.",

                "Need = Maximum − Allocation",

                "A safe state means the system can find an order in which all processes can finish."
            ]
        }

    ]


    # =================================================
    # 5. PAGE TITLE
    # =================================================

    st.markdown(
        '<div class="main-title">🚀 DEADLOCK ESCAPE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'THINK FAST. ALLOCATE SMART. SURVIVE.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")


    # =================================================
    # 6. NAVIGATION STATE
    # =================================================

    if "opening_screen" not in st.session_state:
        st.session_state.opening_screen = 0

    current = st.session_state.opening_screen

    total = len(screens)

    screen = screens[current]


    # =================================================
    # 7. BACKGROUND AND CHARACTER
    # =================================================

    set_background(screen["background"])


    # =================================================
    # 8. PROGRESS INDICATOR
    # =================================================

    st.markdown(
        f'<p class="screen-count">'
        f'SCREEN {current + 1} OF {total}'
        f'</p>',
        unsafe_allow_html=True
    )

    st.progress((current + 1) / total)


    # =================================================
    # 9. LESSON TITLE
    # =================================================

    st.markdown(
        f"""
        <div class="lesson-card">
            <h3>
                {screen["emoji"]} {screen["title"]}
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )


    # =================================================
    # 10. CHARACTER AND DIALOGUE
    # =================================================

    col_character, col_dialogue = st.columns([1, 2])

    with col_character:

        show_character(screen["expression"])

    with col_dialogue:

        st.markdown(
            f"""
            <div class="controller">
                🤖 <b>SYSTEM CONTROLLER</b>
                <br><br>
                {screen["dialogue"]}
            </div>
            """,
            unsafe_allow_html=True
        )


    # =================================================
    # 11. LESSON EXPLANATION
    # =================================================

    st.subheader("📘 Your Mission Briefing")

    for point in screen["explanation"]:
        st.markdown(f"- {point}")


    # =================================================
    # 12. NAVIGATION BUTTONS
    # =================================================

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "⬅️ Back",
            disabled=(current == 0),
            use_container_width=True,
            key="opening_back"
        ):

            st.session_state.opening_screen -= 1
            st.rerun()


    with col2:

        if current < total - 1:

            if st.button(
                "Next ➡️",
                use_container_width=True,
                key="opening_next"
            ):

                st.session_state.opening_screen += 1
                st.rerun()

        else:

            st.success(
                "🎉 Lesson completed! You are ready for the next mission."
            )

            if st.button(
                "🔄 Replay Lesson",
                use_container_width=True,
                key="opening_replay"
            ):

                st.session_state.opening_screen = 0
                st.rerun()


# =====================================================
# 13. RUN FILE INDEPENDENTLY
# =====================================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="Deadlock Escape",
        page_icon="🚀",
        layout="wide"
    )

    show_opening_and_concepts()
