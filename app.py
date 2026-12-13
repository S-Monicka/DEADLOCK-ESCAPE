
import streamlit as st
import streamlit.components.v1 as components

from simulation.opening_and_concepts import show_opening_and_concepts
from simulation.algorithm_lesson import show_algorithm_lesson
from survival_game.survival_ui import show_survival_ui


# ============================================================
# DEADLOCK ESCAPE
# MAIN APPLICATION
# Opening -> Space Door -> Algorithm Lesson -> Survival Mission
# ============================================================


# ------------------------------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="DEADLOCK ESCAPE",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ------------------------------------------------------------
# 2. GLOBAL STYLING
# ------------------------------------------------------------

st.markdown(
    """
    <style>

    #MainMenu,
    footer,
    header {
        visibility: hidden;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        padding-left: 0rem !important;
        padding-right: 0rem !important;
        max-width: 100% !important;
    }

    /* Remove unnecessary gaps between sections */

    div[data-testid="stVerticalBlock"] {
        gap: 0rem;
    }

    /* SPACE DOOR TRANSITION */

    .airlock-scene {
        position: relative;
        width: 100%;
        height: 390px;
        overflow: hidden;
        background:
            radial-gradient(
                ellipse at center,
                #164b70 0%,
                #071b32 42%,
                #020711 100%
            );
        display: flex;
        align-items: center;
        justify-content: center;
        perspective: 900px;
        border-top: 1px solid rgba(0, 220, 255, 0.25);
        border-bottom: 1px solid rgba(0, 220, 255, 0.25);
    }

    .airlock-glow {
        position: absolute;
        width: 35%;
        height: 130%;
        left: 32.5%;
        top: -15%;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(0, 210, 255, 0.2),
            rgba(150, 240, 255, 0.65),
            rgba(0, 210, 255, 0.2),
            transparent
        );
        filter: blur(22px);
        animation: corridorGlow 3s ease-in-out infinite alternate;
    }

    .airlock-light {
        position: absolute;
        z-index: 2;
        width: 100%;
        height: 100%;
        background: radial-gradient(
            ellipse at center,
            rgba(0, 220, 255, 0.24),
            transparent 55%
        );
        animation: lightPulse 3s ease-in-out infinite;
    }

    .door {
        position: absolute;
        z-index: 3;
        top: 0;
        width: 50%;
        height: 100%;
        background:
            linear-gradient(
                90deg,
                #06101e,
                #142b43 45%,
                #071525
            );
        border: 1px solid rgba(0, 210, 255, 0.45);
        box-shadow:
            inset 0 0 35px rgba(0, 0, 0, 0.8),
            0 0 25px rgba(0, 190, 255, 0.15);
    }

    .door-left {
        left: 0;
        border-right: 3px solid #00cfff;
        animation: openLeft 4s ease-in-out forwards;
    }

    .door-right {
        right: 0;
        border-left: 3px solid #00cfff;
        animation: openRight 4s ease-in-out forwards;
    }

    .door::before {
        content: "";
        position: absolute;
        top: 8%;
        bottom: 8%;
        width: 4px;
        background: rgba(0, 220, 255, 0.65);
        box-shadow: 0 0 15px #00cfff;
    }

    .door-left::before {
        right: 12%;
    }

    .door-right::before {
        left: 12%;
    }

    .airlock-content {
        position: relative;
        z-index: 4;
        text-align: center;
        padding: 20px;
        animation: enterText 2s ease both;
    }

    .airlock-label {
        color: #00e0ff;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 5px;
        margin-bottom: 18px;
    }

    .airlock-title {
        color: white;
        font-size: clamp(25px, 4vw, 43px);
        font-weight: 900;
        letter-spacing: 3px;
        text-shadow: 0 0 22px rgba(0, 210, 255, 0.6);
    }

    .airlock-subtitle {
        color: #b6d8ed;
        font-size: 12px;
        letter-spacing: 3px;
        margin-top: 18px;
    }

    .airlock-arrow {
        color: #00e0ff;
        font-size: 28px;
        margin-top: 20px;
        animation: arrowDown 1.3s infinite;
    }

    @keyframes openLeft {
        0% {
            transform: translateX(0);
        }
        100% {
            transform: translateX(-92%);
        }
    }

    @keyframes openRight {
        0% {
            transform: translateX(0);
        }
        100% {
            transform: translateX(92%);
        }
    }

    @keyframes corridorGlow {
        from {
            opacity: 0.35;
            transform: scaleX(0.8);
        }
        to {
            opacity: 1;
            transform: scaleX(1.2);
        }
    }

    @keyframes lightPulse {
        0%, 100% {
            opacity: 0.35;
        }
        50% {
            opacity: 1;
        }
    }

    @keyframes enterText {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes arrowDown {
        0%, 100% {
            transform: translateY(0);
            opacity: 0.5;
        }
        50% {
            transform: translateY(9px);
            opacity: 1;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ------------------------------------------------------------
# 3. OPENING CINEMATIC
# ------------------------------------------------------------

show_opening_and_concepts()


# ------------------------------------------------------------
# 4. SPACE DOOR TRANSITION
# ------------------------------------------------------------

door_html = """
<!DOCTYPE html>
<html>
<head>
<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body {
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: #020711;
    font-family: Arial, sans-serif;
}

.airlock {
    position: relative;
    width: 100%;
    height: 390px;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    background:
        radial-gradient(
            ellipse at center,
            #164b70 0%,
            #071b32 45%,
            #020711 100%
        );
}

.glow {
    position: absolute;
    width: 35%;
    height: 150%;
    left: 32.5%;
    top: -25%;
    background: rgba(0, 210, 255, 0.3);
    filter: blur(35px);
    animation: glow 3s ease-in-out infinite alternate;
}

.door {
    position: absolute;
    top: 0;
    height: 100%;
    width: 50%;
    z-index: 3;
    background: linear-gradient(
        90deg,
        #050d19,
        #17334e,
        #071525
    );
    border: 2px solid #00cfff;
    box-shadow: inset 0 0 40px #000;
}

.left {
    left: 0;
    border-right: 3px solid #00dfff;
    animation: leftOpen 4s ease-in-out forwards;
}

.right {
    right: 0;
    border-left: 3px solid #00dfff;
    animation: rightOpen 4s ease-in-out forwards;
}

.content {
    position: relative;
    z-index: 2;
    text-align: center;
    padding: 20px;
    animation: appear 2s ease both;
}

.label {
    color: #00dfff;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 5px;
    margin-bottom: 18px;
}

.title {
    color: white;
    font-size: clamp(24px, 4vw, 42px);
    font-weight: 900;
    letter-spacing: 3px;
    text-shadow: 0 0 20px #00bfff;
}

.subtitle {
    color: #b6d8ed;
    font-size: 12px;
    letter-spacing: 3px;
    margin-top: 18px;
}

.arrow {
    color: #00dfff;
    font-size: 30px;
    margin-top: 20px;
    animation: arrow 1.3s infinite;
}

@keyframes leftOpen {
    to { transform: translateX(-92%); }
}

@keyframes rightOpen {
    to { transform: translateX(92%); }
}

@keyframes glow {
    from { opacity: 0.3; }
    to { opacity: 1; }
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes arrow {
    50% {
        transform: translateY(10px);
        opacity: 0.5;
    }
}

</style>
</head>

<body>

<div class="airlock">

    <div class="glow"></div>

    <div class="door left"></div>
    <div class="door right"></div>

    <div class="content">

        <div class="label">
            ACCESS GRANTED // LEVEL 02
        </div>

        <div class="title">
            ENTERING MAIN CONTROL DECK
        </div>

        <div class="subtitle">
            BANKER'S ALGORITHM TRAINING MODULE
        </div>

        <div class="arrow">↓</div>

    </div>

</div>

</body>
</html>
"""

components.html(
    door_html,
    height=410,
    scrolling=False
)


# ------------------------------------------------------------
# 5. ALGORITHM LESSON
# ------------------------------------------------------------

show_algorithm_lesson()


# ------------------------------------------------------------
# 6. SURVIVAL MISSION
# ------------------------------------------------------------

show_survival_ui()


# ------------------------------------------------------------
# END OF MAIN APPLICATION
# ------------------------------------------------------------
