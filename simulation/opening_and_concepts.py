
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import json

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BACKGROUND_DIR = PROJECT_ROOT / "assets" / "backgrounds"
SOUNDS_DIR = PROJECT_ROOT / "assets" / "sounds"


def load_image(filename):
    path = BACKGROUND_DIR / filename

    if not path.exists():
        return ""

    try:
        encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
        return f"data:image/png;base64,{encoded}"
    except Exception:
        return ""


def load_audio(filename):
    path = SOUNDS_DIR / filename

    if not path.exists():
        return ""

    try:
        encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
        return f"data:audio/mpeg;base64,{encoded}"
    except Exception:
        return ""


def get_scenes():
    return [
        {
            "kind": "opening",
            "image": load_image("spaceship_exterior.png"),
            "eyebrow": "INCOMING TRANSMISSION",
            "title": "A MISSION BEYOND THE STARS",
            "description": "Your spaceship is travelling through deep space. Every system is functioning, every department is active, and every resource is essential.",
            "extra": """
                <div class="mission-tag">MISSION STATUS: ACTIVE</div>
                <p class="scene-note">A journey through space depends on more than just a powerful engine. It depends on how intelligently the ship manages its resources.</p>
            """
        },
        {
            "kind": "interior",
            "image": load_image("cockpit_main.png"),
            "eyebrow": "SHIP CONTROL CENTRE",
            "title": "WELCOME ABOARD",
            "description": "Inside this spaceship, multiple departments work simultaneously. Each department needs resources to complete its assigned tasks.",
            "extra": """
                <div class="stat-row">
                    <div class="stat-card"><span>05</span><small>ACTIVE PROCESSES</small></div>
                    <div class="stat-card"><span>03</span><small>RESOURCE TYPES</small></div>
                    <div class="stat-card"><span>01</span><small>MISSION</small></div>
                </div>
                <p class="scene-note">Your mission is to understand how the ship distributes resources without allowing its systems to become stuck.</p>
            """
        },
        {
            "kind": "title",
            "image": load_image("cockpit_main.png"),
            "eyebrow": "SYSTEM TRAINING INITIATED",
            "title": "DEADLOCK ESCAPE",
            "description": "Learn how an operating system prevents deadlocks using the Banker's Algorithm.",
            "extra": """
                <div class="title-line"></div>
                <div class="mission-tag">RESOURCE MANAGEMENT • DEADLOCK AVOIDANCE</div>
            """
        },
        {
            "kind": "briefing",
            "image": load_image("briefing_panel.png"),
            "eyebrow": "MISSION BRIEFING",
            "title": "UNDERSTAND THE SYSTEM",
            "description": "Before controlling the ship, you need to understand how its computer system works.",
            "extra": """
                <div class="brief-grid">
                    <div class="brief-card">
                        <div class="brief-symbol">01</div>
                        <h3>Resources</h3>
                        <p>The hardware and system resources required to perform tasks.</p>
                    </div>
                    <div class="brief-card">
                        <div class="brief-symbol">02</div>
                        <h3>Processes</h3>
                        <p>The different tasks running inside the spaceship.</p>
                    </div>
                    <div class="brief-card">
                        <div class="brief-symbol">03</div>
                        <h3>Resource Allocation</h3>
                        <p>How resources are assigned and managed between processes.</p>
                    </div>
                </div>
            """
        },
        {
            "kind": "resources",
            "image": load_image("resource_panel.png"),
            "eyebrow": "SYSTEM COMPONENTS",
            "title": "MEET THE RESOURCES",
            "description": "The spaceship uses three important types of resources. Every process needs some combination of them.",
            "extra": """
                <div class="resource-grid">
                    <div class="resource-card">
                        <div class="illustration">
                            <svg viewBox="0 0 100 100" aria-hidden="true">
                                <rect x="25" y="25" width="50" height="50" rx="8" fill="#173f62" stroke="#63d9ff" stroke-width="3"/>
                                <rect x="37" y="37" width="26" height="26" rx="4" fill="#4fcfff" opacity=".9"/>
                                <path d="M15 35H25 M15 50H25 M15 65H25 M75 35H85 M75 50H85 M75 65H85 M35 15V25 M50 15V25 M65 15V25 M35 75V85 M50 75V85 M65 75V85" stroke="#8be6ff" stroke-width="4" stroke-linecap="round"/>
                                <text x="50" y="55" text-anchor="middle" font-size="10" font-weight="bold" fill="#06233b">CPU</text>
                            </svg>
                        </div>
                        <h2>CPU</h2>
                        <span class="resource-subtitle">PROCESSING POWER</span>
                        <p>The Central Processing Unit executes instructions and performs calculations for the ship's operations.</p>
                    </div>

                    <div class="resource-card">
                        <div class="illustration">
                            <svg viewBox="0 0 100 100" aria-hidden="true">
                                <rect x="12" y="31" width="76" height="38" rx="7" fill="#173f62" stroke="#63d9ff" stroke-width="3"/>
                                <rect x="20" y="38" width="14" height="22" rx="3" fill="#55cfff"/>
                                <rect x="43" y="38" width="14" height="22" rx="3" fill="#55cfff"/>
                                <rect x="66" y="38" width="14" height="22" rx="3" fill="#55cfff"/>
                                <path d="M20 69V79 M31 69V79 M42 69V79 M53 69V79 M64 69V79 M75 69V79 M20 31V22 M31 31V22 M42 31V22 M53 31V22 M64 31V22 M75 31V22" stroke="#8be6ff" stroke-width="3" stroke-linecap="round"/>
                            </svg>
                        </div>
                        <h2>MEMORY</h2>
                        <span class="resource-subtitle">TEMPORARY STORAGE</span>
                        <p>Memory stores the data and instructions required by processes while they are being executed.</p>
                    </div>

                    <div class="resource-card">
                        <div class="illustration">
                            <svg viewBox="0 0 100 100" aria-hidden="true">
                                <rect x="15" y="19" width="70" height="47" rx="6" fill="#173f62" stroke="#63d9ff" stroke-width="3"/>
                                <rect x="23" y="27" width="54" height="31" rx="3" fill="#4fcfff" opacity=".35"/>
                                <path d="M50 66V78 M35 82H65" stroke="#8be6ff" stroke-width="4" stroke-linecap="round"/>
                                <path d="M34 42H65 M59 36L65 42L59 48" fill="none" stroke="#9deaff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
                                <path d="M66 50H35 M41 44L35 50L41 56" fill="none" stroke="#9deaff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
                            </svg>
                        </div>
                        <h2>I/O DEVICES</h2>
                        <span class="resource-subtitle">INPUT / OUTPUT</span>
                        <p>Input and output devices allow the system to receive information and communicate with external equipment.</p>
                    </div>
                </div>
                <div class="bottom-note">THREE RESOURCE TYPES • ONE SHARED SYSTEM</div>
            """
        },
        {
            "kind": "processes",
            "image": load_image("process_panel.png"),
            "eyebrow": "ACTIVE SHIP DEPARTMENTS",
            "title": "MEET THE PROCESSES",
            "description": "A process is a program in execution. Think of each process as a department performing a specific task aboard the spaceship.",
            "extra": """
                <div class="process-grid">
                    <div class="process-card">
                        <div class="process-icon">⌖</div>
                        <div><span>P0</span><h3>Navigation</h3><p>Calculates the ship's route and direction.</p></div>
                    </div>
                    <div class="process-card">
                        <div class="process-icon">◉</div>
                        <div><span>P1</span><h3>Oxygen Control</h3><p>Maintains breathable air throughout the ship.</p></div>
                    </div>
                    <div class="process-card">
                        <div class="process-icon">✦</div>
                        <div><span>P2</span><h3>Engine</h3><p>Controls propulsion and engine operations.</p></div>
                    </div>
                    <div class="process-card">
                        <div class="process-icon">⌁</div>
                        <div><span>P3</span><h3>Communication</h3><p>Manages signals and external communication.</p></div>
                    </div>
                    <div class="process-card">
                        <div class="process-icon">✚</div>
                        <div><span>P4</span><h3>Life Support</h3><p>Maintains essential life-support systems.</p></div>
                    </div>
                </div>
                <div class="bottom-note">FIVE PROCESSES • SHARED RESOURCES</div>
            """
        },
        {
            "kind": "allocation",
            "image": load_image("resource_panel.png"),
            "eyebrow": "HOW THE SYSTEM WORKS",
            "title": "RESOURCE ALLOCATION",
            "description": "Processes request resources to complete their tasks. The operating system must track what each process has and what it may still need.",
            "extra": """
                <div class="allocation-grid">
                    <div class="allocation-card">
                        <span class="allocation-number">01</span>
                        <h3>ALLOCATION</h3>
                        <p>Resources currently assigned to a process.</p>
                    </div>
                    <div class="allocation-card">
                        <span class="allocation-number">02</span>
                        <h3>MAXIMUM</h3>
                        <p>The maximum resources a process may require.</p>
                    </div>
                    <div class="allocation-card">
                        <span class="allocation-number">03</span>
                        <h3>AVAILABLE</h3>
                        <p>Resources currently free and ready to be allocated.</p>
                    </div>
                    <div class="allocation-card">
                        <span class="allocation-number">04</span>
                        <h3>NEED</h3>
                        <p>The additional resources required to finish a process.</p>
                    </div>
                </div>
                <div class="formula-box">
                    <span>THE NEED FORMULA</span>
                    <strong>NEED = MAXIMUM − ALLOCATION</strong>
                </div>
                <p class="scene-note">The system uses this information to determine whether granting a resource request will keep the system in a safe state.</p>
            """
        },
        {
            "kind": "handover",
            "image": load_image("banker_panel.png"),
            "eyebrow": "TRAINING MODULE COMPLETE",
            "title": "READY TO TAKE CONTROL?",
            "description": "You now know the resources, processes and resource allocation. It's time to learn how the operating system avoids deadlocks.",
            "extra": """
                <div class="handover-panel">
                    <div class="handover-step">RESOURCE MANAGEMENT</div>
                    <div class="handover-arrow">↓</div>
                    <div class="handover-step highlight-step">BANKER'S ALGORITHM</div>
                    <div class="handover-arrow">↓</div>
                    <div class="handover-step">SAFE EXECUTION</div>
                </div>
                <p class="scene-note">Continue to the Algorithm Lesson to calculate Need, find a safe sequence and test resource requests.</p>
                <div class="mission-tag">NEXT: BANKER'S ALGORITHM TRAINING</div>
            """
        }
    ]


def build_html(scenes):
    scenes_json = json.dumps(scenes)
    door_sound = load_audio("door opening and closing.mp3")

    html_page = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    background: #020914;
    font-family: 'Segoe UI', Arial, sans-serif;
    color: white;
}

#experience {
    position: relative;
    width: 100%;
    height: 820px;
    overflow-y: auto;
    overflow-x: hidden;
    scroll-behavior: smooth;
    scrollbar-width: thin;
    scrollbar-color: #40bde9 #071525;
}

#stage {
    position: sticky;
    top: 0;
    width: 100%;
    height: 820px;
    overflow: hidden;
    background: #020914;
}

.background-layer {
    position: absolute;
    inset: 0;
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    opacity: 0;
    transition: opacity 1s ease, transform 5s ease;
    transform: scale(1.04);
}

.background-layer.active {
    opacity: 1;
    transform: scale(1);
}

#shade {
    position: absolute;
    inset: 0;
    background: linear-gradient(
        90deg,
        rgba(1, 8, 19, .91),
        rgba(1, 10, 22, .70) 55%,
        rgba(1, 9, 20, .48)
    );
    z-index: 1;
}

#shade::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        180deg,
        rgba(0,0,0,.22),
        transparent 25%,
        transparent 75%,
        rgba(0,0,0,.35)
    );
}

#stars {
    position: absolute;
    inset: 0;
    z-index: 2;
    pointer-events: none;
    overflow: hidden;
}

.star {
    position: absolute;
    width: 2px;
    height: 2px;
    border-radius: 50%;
    background: #bceeff;
    box-shadow: 0 0 8px #5acfff;
    animation: twinkle 3s infinite alternate;
}

@keyframes twinkle {
    from { opacity: .15; }
    to { opacity: .9; }
}

#content {
    position: absolute;
    z-index: 4;
    top: 50%;
    left: 8%;
    width: min(720px, 84%);
    transform: translateY(-45%);
    opacity: 1;
    transition: opacity .35s ease, transform .35s ease;
}

#content.fade-out {
    opacity: 0;
    transform: translateY(-40%);
}

#content.wide-content {
    left: 50%;
    width: min(1160px, 94%);
    transform: translate(-50%, -47%);
    text-align: center;
}

#content.wide-content.fade-out {
    transform: translate(-50%, -42%);
}

.eyebrow {
    color: #62d7ff;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 15px;
    text-shadow: 0 0 15px rgba(55,196,255,.5);
}

h1 {
    font-size: clamp(36px, 5.1vw, 66px);
    line-height: 1.04;
    letter-spacing: 1px;
    margin: 0 0 19px;
    font-weight: 900;
    color: #fff;
    text-shadow: 0 3px 20px rgba(0,0,0,.7);
}

.description {
    font-size: clamp(15px, 1.5vw, 19px);
    line-height: 1.7;
    color: #e1edf8;
    max-width: 720px;
    margin: 0 0 25px;
    text-shadow: 0 2px 10px #000;
}

.wide-content .description {
    max-width: 850px;
    margin: 0 auto 22px;
}

#extra {
    width: 100%;
}

.mission-tag {
    display: inline-block;
    margin-top: 12px;
    padding: 11px 20px;
    border: 1px solid rgba(94,211,255,.6);
    background: rgba(4,39,65,.76);
    color: #8ce3ff;
    letter-spacing: 2px;
    font-size: 12px;
    font-weight: 800;
    border-radius: 5px;
}

.scene-note {
    color: #d8e9f5;
    font-size: 15px;
    line-height: 1.7;
    max-width: 800px;
    margin: 22px auto 0;
    text-shadow: 0 2px 8px #000;
}

.stat-row {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    margin-top: 30px;
}

.stat-card {
    min-width: 145px;
    padding: 18px;
    background: rgba(5,28,48,.78);
    border: 1px solid rgba(89,207,255,.35);
    border-radius: 10px;
    text-align: center;
}

.stat-card span {
    display: block;
    color: #72dfff;
    font-size: 35px;
    font-weight: 900;
}

.stat-card small {
    color: #c4ddeb;
    font-size: 10px;
    letter-spacing: 1.5px;
}

.title-line {
    height: 3px;
    width: 170px;
    margin: 25px 0;
    background: #56d5ff;
    box-shadow: 0 0 20px #56d5ff;
}


.brief-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-top: 25px;
    text-align: left;
}

.brief-card {
    background: rgba(5,24,43,.86);
    border: 1px solid rgba(91,207,255,.35);
    padding: 20px;
    border-radius: 12px;
    min-height: 170px;
}

.brief-symbol {
    color: #64d8ff;
    font-size: 27px;
    font-weight: 900;
}

.brief-card h3 {
    color: #fff;
    font-size: 20px;
    margin: 12px 0 8px;
}

.brief-card p {
    color: #d0e0ed;
    font-size: 14px;
    line-height: 1.5;
    margin: 0;
}

.resource-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 22px;
    width: 100%;
    margin: 20px auto 0;
}

.resource-card {
    min-height: 295px;
    padding: 20px 20px 22px;
    background: linear-gradient(145deg, rgba(5,33,56,.96), rgba(2,17,32,.95));
    border: 1px solid rgba(91,207,255,.5);
    border-radius: 15px;
    box-shadow: 0 10px 30px rgba(0,0,0,.3), inset 0 0 22px rgba(54,176,230,.06);
    text-align: center;
}

.illustration {
    height: 95px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 8px;
}

.illustration svg {
    width: 88px;
    height: 88px;
    filter: drop-shadow(0 0 10px rgba(73,204,255,.4));
}

.resource-card h2 {
    margin: 5px 0;
    font-size: 27px;
    color: #fff;
    font-weight: 900;
}

.resource-subtitle {
    display: block;
    color: #6edcff;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 8px 0 12px;
}

.resource-card p {
    color: #d7e7f3;
    font-size: 14px;
    line-height: 1.55;
    margin: 0;
}

.bottom-note {
    margin: 17px auto 0;
    color: #77dcff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.process-grid {
    display: grid;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    gap: 15px;
    margin-top: 22px;
}

.process-card {
    grid-column: span 2;
    min-height: 155px;
    padding: 18px;
    display: flex;
    gap: 15px;
    align-items: center;
    text-align: left;
    background: linear-gradient(145deg, rgba(5,33,56,.96), rgba(2,17,32,.96));
    border: 1px solid rgba(91,207,255,.43);
    border-radius: 13px;
}

.process-card:nth-child(4) {
    grid-column: 2 / span 2;
}

.process-card:nth-child(5) {
    grid-column: 4 / span 2;
}

.process-icon {
    flex: 0 0 58px;
    width: 58px;
    height: 58px;
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    color: #79e0ff;
    background: rgba(45,158,214,.16);
    border: 1px solid rgba(92,209,255,.48);
    font-size: 35px;
    text-shadow: 0 0 15px #40bfff;
}

.process-card span {
    color: #70dcff;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 2px;
}

.process-card h3 {
    font-size: 18px;
    margin: 5px 0;
    color: white;
}

.process-card p {
    font-size: 12px;
    line-height: 1.5;
    color: #d1e1ed;
    margin: 0;
}

.allocation-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 13px;
    margin-top: 25px;
}

.allocation-card {
    padding: 17px;
    text-align: left;
    background: rgba(5,30,50,.9);
    border: 1px solid rgba(91,207,255,.4);
    border-radius: 12px;
}

.allocation-number {
    color: #69d9ff;
    font-size: 23px;
    font-weight: 900;
}

.allocation-card h3 {
    font-size: 16px;
    margin: 8px 0;
    color: white;
}

.allocation-card p {
    color: #d1e1ed;
    font-size: 13px;
    line-height: 1.5;
    margin: 0;
}

.formula-box {
    margin: 20px auto 0;
    padding: 16px;
    max-width: 550px;
    background: rgba(4,39,65,.9);
    border: 1px solid rgba(93,211,255,.65);
    border-radius: 10px;
}

.formula-box span {
    display: block;
    font-size: 10px;
    letter-spacing: 3px;
    color: #6edcff;
    margin-bottom: 8px;
}

.formula-box strong {
    font-size: clamp(20px, 3vw, 30px);
    color: white;
}

.handover-panel {
    max-width: 470px;
    margin: 20px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
}

.handover-step {
    padding: 13px 15px;
    border: 1px solid rgba(91,207,255,.45);
    background: rgba(4,29,49,.88);
    color: #e3f4ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    border-radius: 7px;
}

.highlight-step {
    background: rgba(10,87,125,.9);
    color: #fff;
    border-color: #6ddfff;
    box-shadow: 0 0 20px rgba(74,196,255,.2);
}

.handover-arrow {
    color: #69dfff;
    font-size: 22px;
}

#top-hud {
    position: absolute;
    z-index: 5;
    top: 20px;
    left: 25px;
    right: 25px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #b9d9eb;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    pointer-events: none;
}

#progress-wrap {
    position: absolute;
    z-index: 5;
    bottom: 23px;
    left: 25px;
    right: 25px;
    height: 3px;
    background: rgba(255,255,255,.2);
}

#progress {
    height: 100%;
    width: 0;
    background: #63d9ff;
    box-shadow: 0 0 12px #63d9ff;
    transition: width .35s ease;
}

#counter {
    position: absolute;
    z-index: 5;
    bottom: 36px;
    right: 28px;
    color: #d5efff;
    font-size: 11px;
    letter-spacing: 2px;
}

#scroll-hint {
    position: absolute;
    z-index: 5;
    bottom: 36px;
    left: 28px;
    color: #b8d6e7;
    font-size: 10px;
    letter-spacing: 2px;
    animation: hint 1.5s infinite alternate;
}

@keyframes hint {
    from { opacity: .4; transform: translateY(0); }
    to { opacity: 1; transform: translateY(4px); }
}

#steps .step {
    height: 380px;
    pointer-events: none;
}

@media(max-width: 800px) {
    #experience, #stage {
        height: 820px;
    }

    #content {
        left: 6%;
        width: 88%;
        top: 48%;
    }

    #content.wide-content {
        width: 94%;
    }

    .resource-grid {
        gap: 10px;
    }

    .resource-card {
        padding: 12px;
        min-height: 310px;
    }

    .resource-card h2 {
        font-size: 21px;
    }

    .resource-card p {
        font-size: 12px;
    }

    .process-grid {
        gap: 9px;
    }

    .process-card {
        padding: 12px;
        gap: 8px;
    }

    .process-icon {
        flex-basis: 43px;
        width: 43px;
        height: 43px;
        font-size: 25px;
    }

    .process-card h3 {
        font-size: 15px;
    }

    .process-card p {
        font-size: 11px;
    }

    .allocation-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media(max-width: 560px) {
    #experience, #stage {
        height: 820px;
    }

    #content {
        top: 46%;
    }

    .brief-grid {
        grid-template-columns: 1fr;
        gap: 8px;
    }

    .brief-card {
        min-height: auto;
        padding: 12px;
    }

    .brief-card h3 {
        font-size: 16px;
        margin: 4px 0;
    }

    .brief-card p {
        font-size: 12px;
    }

    .resource-grid {
        grid-template-columns: 1fr;
        gap: 8px;
        max-height: 490px;
        overflow-y: auto;
        padding-right: 5px;
    }

    .resource-card {
        min-height: auto;
        display: grid;
        grid-template-columns: 65px 1fr;
        grid-template-rows: auto auto auto;
        column-gap: 12px;
        text-align: left;
        padding: 10px;
    }

    .illustration {
        grid-row: 1 / span 3;
        height: 65px;
        margin: 0;
    }

    .illustration svg {
        width: 60px;
        height: 60px;
    }

    .resource-card h2 {
        font-size: 18px;
        margin: 0;
    }

    .resource-subtitle {
        margin: 3px 0;
    }

    .resource-card p {
        font-size: 11px;
    }

    .process-grid {
        grid-template-columns: 1fr;
        max-height: 450px;
        overflow-y: auto;
    }

    .process-card,
    .process-card:nth-child(4),
    .process-card:nth-child(5) {
        grid-column: auto;
        min-height: 75px;
    }

    .allocation-grid {
        gap: 8px;
    }

    .allocation-card {
        padding: 10px;
    }

    .allocation-card h3 {
        font-size: 13px;
    }

    .allocation-card p {
        font-size: 11px;
    }

    .handover-panel {
        flex-direction: column;
    }

    .handover-arrow {
        transform: rotate(0deg);
    }

    .bottom-note {
        font-size: 9px;
        letter-spacing: 1px;
    }

    #top-hud {
        left: 12px;
        right: 12px;
        font-size: 8px;
    }
}
</style>
</head>

<body>
<div id="experience">

    <audio id="doorSound" preload="auto">
        <source src="__DOOR_SOUND__" type="audio/mpeg">
    </audio>

    <div id="stage">
        <div id="bgOne" class="background-layer active"></div>
        <div id="bgTwo" class="background-layer"></div>
        <div id="shade"></div>
        <div id="stars"></div>

        <div id="top-hud">
            <span>DEADLOCK ESCAPE</span>
            <span>SPACECRAFT SYSTEM // TRAINING MODE</span>
        </div>

        <div id="content">
            <div class="eyebrow" id="eyebrow"></div>
            <h1 id="title"></h1>
            <p class="description" id="description"></p>
            <div id="extra"></div>
        </div>

        <div id="scroll-hint">SCROLL TO CONTINUE ↓</div>
        <div id="counter">01 / 08</div>
        <div id="progress-wrap"><div id="progress"></div></div>
    </div>

    <div id="steps"></div>
</div>

<script>
const scenes = __SCENES__;
const STEP_HEIGHT = 380;

const experience = document.getElementById("experience");
const content = document.getElementById("content");
const bgOne = document.getElementById("bgOne");
const bgTwo = document.getElementById("bgTwo");

let activeIndex = -1;
let activeLayer = 1;
let sceneTimer = null;
let doorSoundPlayed = false;

const steps = document.getElementById("steps");

scenes.forEach(() => {
    const step = document.createElement("div");
    step.className = "step";
    steps.appendChild(step);
});

// Create stars.
const stars = document.getElementById("stars");

for (let i = 0; i < 65; i++) {
    const star = document.createElement("div");
    star.className = "star";
    star.style.left = Math.random() * 100 + "%";
    star.style.top = Math.random() * 100 + "%";
    star.style.animationDelay = Math.random() * 3 + "s";
    stars.appendChild(star);
}

function setBackground(scene, immediate = false) {
    const nextLayer = activeLayer === 1 ? bgTwo : bgOne;

    nextLayer.style.backgroundImage = scene.image
        ? `url("${scene.image}")`
        : "linear-gradient(135deg, #06192e, #020914)";

    if (immediate) {
        bgOne.classList.remove("active");
        bgTwo.classList.remove("active");
        nextLayer.classList.add("active");
    } else {
        nextLayer.classList.add("active");
    }

    const oldLayer = activeLayer === 1 ? bgOne : bgTwo;

    if (!immediate) {
        oldLayer.classList.remove("active");
    }

    activeLayer = activeLayer === 1 ? 2 : 1;
}

function showScene(index, immediate = false) {
    index = Math.max(0, Math.min(index, scenes.length - 1));

    if (index === activeIndex && !immediate) {
        return;
    }

    activeIndex = index;
    const scene = scenes[index];

    clearTimeout(sceneTimer);

    // Play the door sound once when the handover scene appears.
    if (scene.kind === "handover" && !doorSoundPlayed) {
        const doorSound = document.getElementById("doorSound");

        if (doorSound) {
            doorSound.currentTime = 0;

            doorSound.play()
                .then(() => {
                    doorSoundPlayed = true;
                })
                .catch((error) => {
                    console.log("Door sound could not autoplay:", error);
                });
        }
    }

    const updateContent = () => {
        setBackground(scene, immediate);

        document.getElementById("eyebrow").textContent = scene.eyebrow;
        document.getElementById("title").textContent = scene.title;
        document.getElementById("description").textContent = scene.description;

        // Scene content is authored in this file.
        document.getElementById("extra").innerHTML = scene.extra;

        const wideScenes = ["resources", "processes", "allocation", "briefing", "handover"];
        content.classList.toggle("wide-content", wideScenes.includes(scene.kind));

        document.getElementById("counter").textContent =
            String(index + 1).padStart(2, "0") + " / " +
            String(scenes.length).padStart(2, "0");

        document.getElementById("progress").style.width =
            ((index + 1) / scenes.length * 100) + "%";

        content.classList.remove("fade-out");
    };

    if (immediate) {
        updateContent();
    } else {
        content.classList.add("fade-out");
        sceneTimer = setTimeout(updateContent, 300);
    }
}

function updateActiveScene() {
    const scrollPosition = experience.scrollTop;
    const index = Math.floor((scrollPosition + 30) / STEP_HEIGHT);
    showScene(index);
}

let scrollFrame = null;

experience.addEventListener("scroll", () => {
    if (scrollFrame) {
        cancelAnimationFrame(scrollFrame);
    }

    scrollFrame = requestAnimationFrame(updateActiveScene);
});

// Initialize exactly once.
bgOne.style.backgroundImage = scenes[0].image
    ? `url("${scenes[0].image}")`
    : "linear-gradient(135deg, #06192e, #020914)";

showScene(0, true);
</script>
</body>
</html>
"""
    html_page = html_page.replace("__SCENES__", scenes_json)
    html_page = html_page.replace("__DOOR_SOUND__", door_sound)

    return html_page


def show_opening_and_concepts():
    scenes = get_scenes()

    missing = [
        name for name in [
            "spaceship_exterior.png",
            "cockpit_main.png",
            "briefing_panel.png",
            "resource_panel.png",
            "process_panel.png",
            "banker_panel.png"
        ]
        if not (BACKGROUND_DIR / name).exists()
    ]

    if missing:
        st.warning(
            "Some background images were not found: " + ", ".join(missing)
        )

    if not (SOUNDS_DIR / "door opening and closing.mp3").exists():
        st.warning(
            "Door sound not found. Check assets/sounds/door opening and closing.mp3"
        )

    page = build_html(scenes)
    components.html(page, height=835, scrolling=False)

if __name__ == "__main__":
    st.set_page_config(
        page_title="Deadlock Escape",
        page_icon="🚀",
        layout="wide"
    )

    st.markdown(
        """
        <style>
        #MainMenu, footer, header {
            visibility: hidden;
        }
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    show_opening_and_concepts()
