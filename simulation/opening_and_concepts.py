import streamlit as st


def show_opening_and_concepts():

    # -------------------------------
    # 1. SCI-FI CONTROL ROOM DESIGN
    # -------------------------------

    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #071426, #102744, #091525);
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
        background: #142e49;
        border-left: 5px solid #42d9ff;
        border-radius: 12px;
        padding: 18px;
        margin: 18px 0;
        color: white;
        font-size: 17px;
    }

    .lesson-card {
        background: #10243b;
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
    }
    </style>
    """, unsafe_allow_html=True)

    # -------------------------------
    # 2. LESSON SCREEN CONTENT
    # -------------------------------

    screens = [
        {
            "title": "Welcome Aboard, Space Explorer!",
            "emoji": "🚀",
            "dialogue": (
                "Welcome aboard, Space Explorer! I'm your System "
                "Controller. Our spaceship has several important "
                "resources. Your mission is to understand how the "
                "Operating System manages them."
            ),
            "explanation": [
                "An Operating System (OS) manages computer resources.",
                "It helps different programs work properly."
            ]
        },

        {
            "title": "Meet the Spaceship Resources",
            "emoji": "🖥️",
            "dialogue": (
                "Our spaceship depends on three important resources. "
                "Let's meet them!"
            ),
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
                "Each department has a task to perform. In an operating "
                "system, these running tasks are called processes."
            ),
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

    # -------------------------------
    # 3. PAGE TITLE
    # -------------------------------

    st.markdown(
        '<div class="main-title">🚀 DEADLOCK ESCAPE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">THINK FAST. ALLOCATE SMART. SURVIVE.</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    # -------------------------------
    # 4. NAVIGATION STATE
    # -------------------------------

    if "opening_screen" not in st.session_state:
        st.session_state.opening_screen = 0

    current = st.session_state.opening_screen
    total = len(screens)

    screen = screens[current]

    # -------------------------------
    # 5. PROGRESS INDICATOR
    # -------------------------------

    st.markdown(
        f'<p class="screen-count">SCREEN {current + 1} OF {total}</p>',
        unsafe_allow_html=True
    )

    st.progress((current + 1) / total)

    # -------------------------------
    # 6. LESSON DISPLAY
    # -------------------------------

    st.markdown(
        f'<div class="lesson-card">'
        f'<h3>{screen["emoji"]} {screen["title"]}</h3>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="controller">'
        f'🤖 <b>SYSTEM CONTROLLER</b><br><br>'
        f'{screen["dialogue"]}'
        f'</div>',
        unsafe_allow_html=True
    )

    st.subheader("📘 Your Mission Briefing")

    for point in screen["explanation"]:
        st.markdown(f"- {point}")

    # -------------------------------
    # 7. NEXT AND BACK BUTTONS
    # -------------------------------

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "⬅️ Back",
            disabled=(current == 0),
            use_container_width=True
        ):
            st.session_state.opening_screen -= 1
            st.rerun()

    with col2:
        if current < total - 1:
            if st.button("Next ➡️", use_container_width=True):
                st.session_state.opening_screen += 1
                st.rerun()
        else:
            st.success("🎉 Lesson completed! You are ready for the next mission.")

            if st.button("🔄 Replay Lesson", use_container_width=True):
                st.session_state.opening_screen = 0
                st.rerun()


# -------------------------------
# 8. RUN THIS FILE INDEPENDENTLY
# -------------------------------

if __name__ == "__main__":
    st.set_page_config(
        page_title="Deadlock Escape",
        page_icon="🚀",
        layout="centered"
    )
    show_opening_and_concepts()
