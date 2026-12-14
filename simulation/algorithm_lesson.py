
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64
import json
import html


# ============================================================
# DEADLOCK ESCAPE
# SIMULATION MEMBER B - BANKER'S ALGORITHM LESSON
# Cinematic scroll-based teaching experience
# ============================================================


# ------------------------------------------------------------
# 1. PROJECT DATA
# ------------------------------------------------------------

RESOURCES = ["CPU", "Memory", "Devices"]

PROCESSES = [
    "P0 - Navigation",
    "P1 - Oxygen Control",
    "P2 - Engine",
    "P3 - Communication",
    "P4 - Life Support"
]

ALLOCATION = [
    [1, 0, 1],
    [1, 1, 0],
    [2, 0, 1],
    [0, 1, 1],
    [1, 0, 0]
]

MAXIMUM = [
    [5, 3, 2],
    [2, 2, 1],
    [4, 1, 2],
    [1, 2, 2],
    [3, 2, 1]
]

AVAILABLE = [2, 2, 2]

EXECUTION_ORDER = [1, 2, 3, 4, 0]

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKGROUND_DIR = PROJECT_ROOT / "assets" / "backgrounds"

# CRASH SOUND
SOUND_DIR = PROJECT_ROOT / "assets" / "sounds"
CRASH_SOUND_PATH = SOUND_DIR / "crashing sound.mp3"


# ------------------------------------------------------------
# 2. BANKER'S ALGORITHM CALCULATIONS
# ------------------------------------------------------------

def calculate_need(maximum, allocation):
    return [
        [
            maximum[i][j] - allocation[i][j]
            for j in range(len(maximum[i]))
        ]
        for i in range(len(maximum))
    ]


NEED = calculate_need(MAXIMUM, ALLOCATION)


def safety_check(available, allocation, need):
    work = available.copy()
    finish = [False] * len(allocation)
    safe_sequence = []

    while len(safe_sequence) < len(allocation):
        found = False

        for i in range(len(allocation)):
            if finish[i]:
                continue

            if all(
                need[i][j] <= work[j]
                for j in range(len(work))
            ):
                for j in range(len(work)):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(i)
                found = True
                break

        if not found:
            break

    return all(finish), safe_sequence, work, finish


# ------------------------------------------------------------
# 3. BACKGROUND IMAGE LOADER
# ------------------------------------------------------------

def load_image(filename):
    path = BACKGROUND_DIR / filename

    if not path.exists():
        return ""

    try:
        encoded = base64.b64encode(
            path.read_bytes()
        ).decode("utf-8")

        return f"data:image/png;base64,{encoded}"

    except Exception:
        return ""


# ------------------------------------------------------------
# 4. HTML CONTENT HELPERS
# ------------------------------------------------------------

def make_matrix(matrix, row_names, highlight=None):
    header = "".join(
        f"<th>{html.escape(str(resource))}</th>"
        for resource in RESOURCES
    )

    rows = ""

    for i, row in enumerate(matrix):
        cells = "".join(
            f"<td>{value}</td>"
            for value in row
        )

        row_class = (
            "highlight-row"
            if highlight == i
            else ""
        )

        rows += f"""
            <tr class="{row_class}">
                <th>{html.escape(row_names[i])}</th>
                {cells}
            </tr>
        """

    return f"""
        <div class="matrix-wrap">
            <table class="matrix">
                <thead>
                    <tr>
                        <th>PROCESS</th>
                        {header}
                    </tr>
                </thead>
                <tbody>{rows}</tbody>
            </table>
        </div>
    """


def make_vector(values, label, highlight=False):
    cells = "".join(
        f'<div class="vector-cell">{value}</div>'
        for value in values
    )

    extra_class = "vector-highlight" if highlight else ""

    return f"""
        <div class="vector-box {extra_class}">
            <div class="vector-label">{html.escape(label)}</div>
            <div class="vector-values">{cells}</div>
        </div>
    """


def make_finish(finish, active=None):
    items = ""

    for i, value in enumerate(finish):
        status = "completed" if value else "pending"

        if active == i:
            status += " current"

        items += f"""
            <div class="finish-item {status}">
                <span>{PROCESSES[i].split(' - ')[0]}</span>
                <strong>{str(value).upper()}</strong>
            </div>
        """

    return f'<div class="finish-grid">{items}</div>'


# ------------------------------------------------------------
# 5. BUILD THE LESSON SCENES
# ------------------------------------------------------------

def build_scenes():

    scenes = []

    def add_scene(kind, image, eyebrow, title, description, extra):
        scenes.append({
            "kind": kind,
            "image": load_image(image),
            "eyebrow": eyebrow,
            "title": title,
            "description": description,
            "extra": extra
        })

    # SCENE 1 - INTRODUCTION

    add_scene(
        "intro",
        "cockpit_main.png",
        "SYSTEM TRAINING CENTRE",
        "BANKER'S ALGORITHM",
        "The spaceship has multiple processes competing for limited resources. We must make sure that granting a request does not leave the system in an unsafe state.",
        """
        <div class="hero-panel">
            <div class="hero-symbol">⌘</div>
            <h2>THE MISSION</h2>
            <p>Learn how the operating system checks resource availability, finds a safe sequence and avoids deadlock.</p>
            <div class="mission-tag">TRAINING MODE ACTIVATED</div>
        </div>
        """
    )

    # SCENE 2 - ALLOCATION MATRIX

    add_scene(
        "matrix",
        "resource_panel.png",
        "STEP 01 / SYSTEM DATA",
        "ALLOCATION MATRIX",
        "The Allocation Matrix tells us how many resources are currently assigned to each process.",
        make_matrix(ALLOCATION, PROCESSES) + """
            <div class="explanation-panel">
                <strong>How to read it</strong>
                <p>For example, P0 currently holds 1 CPU, 0 Memory and 1 Device.</p>
                <p>These resources are already allocated to the process.</p>
            </div>
            """
    )

    # SCENE 3 - MAXIMUM MATRIX

    add_scene(
        "matrix",
        "resource_panel.png",
        "STEP 02 / SYSTEM DATA",
        "MAXIMUM MATRIX",
        "The Maximum Matrix shows the maximum number of resources each process may need to complete its execution.",
        make_matrix(MAXIMUM, PROCESSES) + """
            <div class="explanation-panel">
                <strong>Example: P0 - Navigation</strong>
                <p>P0 may require a maximum of 5 CPUs, 3 Memory units and 2 Devices.</p>
                <p>This is its declared maximum requirement, not its current allocation.</p>
            </div>
            """
    )

    # SCENE 4 - AVAILABLE RESOURCES

    add_scene(
        "available",
        "cockpit_main.png",
        "STEP 03 / SYSTEM DATA",
        "AVAILABLE RESOURCES",
        "Available represents the resources that are currently free and ready to be allocated.",
        make_vector(AVAILABLE, "AVAILABLE RESOURCES", True) + """
            <div class="resource-explain-grid">
                <div class="mini-card">
                    <span>CPU</span>
                    <strong>2</strong>
                    <small>Available units</small>
                </div>
                <div class="mini-card">
                    <span>MEMORY</span>
                    <strong>2</strong>
                    <small>Available units</small>
                </div>
                <div class="mini-card">
                    <span>DEVICES</span>
                    <strong>2</strong>
                    <small>Available units</small>
                </div>
            </div>
            <div class="explanation-panel">
                <strong>Remember</strong>
                <p>Available resources are not currently assigned to any process.</p>
            </div>
            """
    )

    # SCENE 5 - NEED FORMULA

    add_scene(
        "calculation",
        "banker_panel.png",
        "STEP 04 / CALCULATION",
        "CALCULATING NEED",
        "Need tells us how many additional resources a process still requires to finish execution.",
        """
        <div class="formula-box">
            <span>THE NEED FORMULA</span>
            <strong>NEED = MAXIMUM − ALLOCATION</strong>
        </div>

        <div class="calculation-explanation">
            <div class="calc-part">
                <span>MAXIMUM</span>
                <strong>What a process may require</strong>
            </div>
            <div class="calc-minus">−</div>
            <div class="calc-part">
                <span>ALLOCATION</span>
                <strong>What it already has</strong>
            </div>
            <div class="calc-equals">=</div>
            <div class="calc-part result-part">
                <span>NEED</span>
                <strong>What it still requires</strong>
            </div>
        </div>
        """
    )

    # SCENE 6 - NEED EXAMPLE 1

    add_scene(
        "calculation",
        "banker_panel.png",
        "NEED MATRIX / EXAMPLE 01",
        "P0 - NAVIGATION",
        "Let's calculate the additional resources required by the Navigation process.",
        """
        <div class="example-calculation">
            <div class="example-column">
                <span>MAXIMUM</span>
                <strong>[5, 3, 2]</strong>
            </div>
            <div class="example-symbol">−</div>
            <div class="example-column">
                <span>ALLOCATION</span>
                <strong>[1, 0, 1]</strong>
            </div>
        </div>

        <div class="calculation-rows">
            <div><span>CPU</span><strong>5 − 1 = 4</strong></div>
            <div><span>Memory</span><strong>3 − 0 = 3</strong></div>
            <div><span>Devices</span><strong>2 − 1 = 1</strong></div>
        </div>

        <div class="result-banner">
            NEED FOR P0 = [4, 3, 1]
        </div>
        """
    )

    # SCENE 7 - NEED EXAMPLE 2

    add_scene(
        "calculation",
        "banker_panel.png",
        "NEED MATRIX / EXAMPLE 02",
        "P1 - OXYGEN CONTROL",
        "Now let's calculate the Need for the Oxygen Control process.",
        """
        <div class="example-calculation">
            <div class="example-column">
                <span>MAXIMUM</span>
                <strong>[2, 2, 1]</strong>
            </div>
            <div class="example-symbol">−</div>
            <div class="example-column">
                <span>ALLOCATION</span>
                <strong>[1, 1, 0]</strong>
            </div>
        </div>

        <div class="calculation-rows">
            <div><span>CPU</span><strong>2 − 1 = 1</strong></div>
            <div><span>Memory</span><strong>2 − 1 = 1</strong></div>
            <div><span>Devices</span><strong>1 − 0 = 1</strong></div>
        </div>

        <div class="result-banner">
            NEED FOR P1 = [1, 1, 1]
        </div>
        """
    )

    # SCENE 8 - COMPLETE NEED MATRIX

    add_scene(
        "matrix",
        "resource_panel.png",
        "STEP 05 / CALCULATION RESULT",
        "COMPLETE NEED MATRIX",
        "The same subtraction is performed for all five processes. This gives us the complete Need Matrix.",
        make_matrix(NEED, PROCESSES) + """
            <div class="explanation-panel">
                <strong>Important observation</strong>
                <p>Each Need value represents the additional resources required by that process.</p>
                <p>We will compare these values with Work when checking whether a process can execute.</p>
            </div>
            """
    )

    # SCENE 9 - SAFETY ALGORITHM

    add_scene(
        "safety",
        "banker_panel.png",
        "STEP 06 / DEADLOCK AVOIDANCE",
        "THE SAFETY ALGORITHM",
        "Now that we know Allocation, Maximum, Available and Need, we can check whether the system is in a safe state.",
        """
        <div class="safety-concepts">
            <div class="safety-card">
                <div class="safety-symbol">W</div>
                <h3>WORK</h3>
                <p>Represents the resources currently available for processes to use.</p>
                <small>Initially: Work = Available</small>
            </div>
            <div class="safety-card">
                <div class="safety-symbol">F</div>
                <h3>FINISH</h3>
                <p>A Boolean array that tracks whether each process has completed.</p>
                <small>Initially: All False</small>
            </div>
        </div>

        <div class="formula-box">
            <span>PROCESS EXECUTION CONDITION</span>
            <strong>NEED[i] ≤ WORK</strong>
        </div>

        <div class="explanation-panel">
            <strong>What happens when the condition is satisfied?</strong>
            <p>1. Allow the process to execute.</p>
            <p>2. Release its allocated resources.</p>
            <p>3. Update Work = Work + Allocation[i].</p>
            <p>4. Set Finish[i] = True.</p>
        </div>
        """
    )

    # SCENE 10 - INITIAL STATE

    initial_finish = [False] * len(PROCESSES)

    add_scene(
        "check",
        "cockpit_main.png",
        "SAFETY SIMULATION / INITIAL STATE",
        "LET'S FIND A SAFE SEQUENCE",
        "The Safety Algorithm starts with Work equal to Available. Every process is initially marked as unfinished.",
        make_vector(AVAILABLE, "INITIAL WORK", True)
        + make_finish(initial_finish)
        + """
        <div class="explanation-panel">
            <strong>First, check P0 - Navigation</strong>
            <p>Need for P0 = [4, 3, 1]</p>
            <p>Work = [2, 2, 2]</p>
            <div class="comparison-line">
                [4, 3, 1] ≤ [2, 2, 2]
            </div>
            <div class="status-danger">NOT SATISFIED — P0 CANNOT EXECUTE YET</div>
            <p>P0 needs more CPU and Memory than the system currently has available.</p>
            <p>We will check another process instead.</p>
        </div>
        """
    )

    # SCENES 11-20 - PROCESS CHECKS AND EXECUTION

    work = AVAILABLE.copy()
    finish = [False] * len(PROCESSES)

    descriptions = {
        1: "Oxygen Control has enough resources to complete its task.",
        2: "The Engine process can now execute using the available resources.",
        3: "Communication has enough resources to finish its task.",
        4: "Life Support can execute with the resources currently available.",
        0: "Navigation can finally execute after the other processes release resources."
    }

    for process_index in EXECUTION_ORDER:

        process_name = PROCESSES[process_index]
        current_need = NEED[process_index]
        current_work = work.copy()

        comparisons = ""

        for j, resource in enumerate(RESOURCES):
            satisfied = current_need[j] <= current_work[j]
            status = "pass" if satisfied else "fail"
            symbol = "✓" if satisfied else "✕"

            comparisons += f"""
                <div class="comparison-card {status}">
                    <span>{resource}</span>
                    <strong>{current_need[j]} ≤ {current_work[j]}</strong>
                    <small>{symbol} {"Satisfied" if satisfied else "Not satisfied"}</small>
                </div>
            """

        check_extra = f"""
            <div class="current-process">
                <span>PROCESS UNDER CHECK</span>
                <h2>{html.escape(process_name)}</h2>
            </div>

            <div class="work-need-row">
                {make_vector(current_need, "PROCESS NEED")}
                {make_vector(current_work, "CURRENT WORK", True)}
            </div>

            <h3 class="subheading">Compare each resource</h3>
            <div class="comparison-grid">{comparisons}</div>

            <div class="status-success">
                ✓ ALL CONDITIONS SATISFIED
            </div>

            <div class="explanation-panel">
                <strong>Decision</strong>
                <p>{html.escape(descriptions[process_index])}</p>
                <p>Since every Need value is less than or equal to Work, this process can safely execute.</p>
            </div>

            {make_finish(finish, process_index)}
        """

        add_scene(
            "check",
            "banker_panel.png",
            f"SAFETY SIMULATION / CHECK {process_index}",
            f"CHECK {process_name.split(' - ')[0]}",
            f"Can {process_name} complete with the currently available resources?",
            check_extra
        )

        updated_work = [
            work[j] + ALLOCATION[process_index][j]
            for j in range(len(RESOURCES))
        ]

        released = ALLOCATION[process_index].copy()
        finish[process_index] = True

        release_cards = ""

        for j, resource in enumerate(RESOURCES):
            release_cards += f"""
                <div class="release-card">
                    <span>{resource}</span>
                    <strong>{work[j]} + {released[j]}</strong>
                    <small>Updated: {updated_work[j]}</small>
                </div>
            """

        execute_extra = f"""
            <div class="execution-success">
                <div class="success-symbol">✓</div>
                <h2>{html.escape(process_name)}</h2>
                <p>PROCESS COMPLETED SUCCESSFULLY</p>
            </div>

            <h3 class="subheading">Releasing allocated resources</h3>

            <div class="release-grid">{release_cards}</div>

            {make_vector(updated_work, "UPDATED WORK", True)}

            <div class="formula-box">
                <span>RESOURCE RELEASE RULE</span>
                <strong>WORK = WORK + ALLOCATION[i]</strong>
            </div>

            {make_finish(finish)}
        """

        add_scene(
            "execute",
            "cockpit_main.png",
            "SAFETY SIMULATION / EXECUTION",
            f"{process_name.split(' - ')[0]} COMPLETED",
            "When a process finishes, it releases the resources allocated to it. These resources become available for other processes.",
            execute_extra
        )

        work = updated_work

    # FINAL SAFE SEQUENCE

    sequence_text = " → ".join(
        PROCESSES[i].split(" - ")[0]
        for i in EXECUTION_ORDER
    )

    add_scene(
        "success",
        "banker_panel.png",
        "SAFETY SIMULATION / RESULT",
        "SYSTEM IS IN A SAFE STATE",
        "Every process has successfully completed execution. All Finish values are True.",
        f"""
        <div class="safe-sequence-box">
            <span>THE SAFE SEQUENCE</span>
            <strong>{sequence_text}</strong>
        </div>

        {make_vector(work, "FINAL WORK", True)}

        {make_finish(finish)}

        <div class="status-success large-status">
            ALL FIVE PROCESSES COMPLETED
        </div>

        <div class="explanation-panel">
            <strong>What did we prove?</strong>
            <p>We found an order in which every process can finish without causing a deadlock.</p>
            <p>Therefore, the current system state is safe.</p>
        </div>
        """
    )

    # RESOURCE REQUEST DEMONSTRATION

    request = [2, 1, 1]

    request_checks = ""

    for j, resource in enumerate(RESOURCES):
        request_checks += f"""
            <div class="comparison-card pass">
                <span>{resource}</span>
                <strong>{request[j]} ≤ {NEED[0][j]}</strong>
                <small>Request ≤ Need</small>
            </div>
        """

    add_scene(
        "request",
        "resource_panel.png",
        "ADDITIONAL CHALLENGE / RESOURCE REQUEST",
        "A NEW RESOURCE REQUEST",
        "P0 - Navigation requests [2, 1, 1]. Before granting it, the operating system must perform two important checks.",
        f"""
        <div class="request-main">
            <span>P0 REQUESTS</span>
            <strong>[2, 1, 1]</strong>
        </div>

        <div class="comparison-grid">{request_checks}</div>

        <div class="explanation-panel">
            <strong>Check 1: Request ≤ Need</strong>
            <p>The process must not request more than its declared remaining requirement.</p>

            <strong>Check 2: Request ≤ Available</strong>
            <p>The system must currently have enough free resources to grant the request.</p>
        </div>

        <div class="status-success">
            BOTH INITIAL CHECKS PASS
        </div>
        """
    )

    tentative_available = [
        AVAILABLE[j] - request[j]
        for j in range(len(RESOURCES))
    ]

    tentative_allocation = [
        row.copy() for row in ALLOCATION
    ]

    tentative_need = [
        row.copy() for row in NEED
    ]

    for j in range(len(RESOURCES)):
        tentative_allocation[0][j] += request[j]
        tentative_need[0][j] -= request[j]

    add_scene(
        "request",
        "banker_panel.png",
        "RESOURCE REQUEST / TENTATIVE STATE",
        "TEST BEFORE GRANTING",
        "The request passes both initial checks. The system now temporarily applies the request and checks whether the new state remains safe.",
        f"""
        <div class="tentative-grid">
            <div class="tentative-card">
                <span>TENTATIVE AVAILABLE</span>
                <strong>{tentative_available}</strong>
            </div>
            <div class="tentative-card">
                <span>P0 ALLOCATION</span>
                <strong>{tentative_allocation[0]}</strong>
            </div>
            <div class="tentative-card">
                <span>P0 NEED</span>
                <strong>{tentative_need[0]}</strong>
            </div>
        </div>

        <div class="explanation-panel">
            <strong>Important</strong>
            <p>These changes are temporary. The original system state is not permanently changed until the safety check succeeds.</p>
        </div>

        <div class="formula-box">
            <span>NEXT STEP</span>
            <strong>RUN THE SAFETY ALGORITHM AGAIN</strong>
        </div>
        """
    )

    is_safe, request_sequence, request_final_work, request_finish = safety_check(
        tentative_available,
        tentative_allocation,
        tentative_need
    )

    if is_safe:
        request_result = f"""
            <div class="status-success large-status">
                TENTATIVE STATE IS SAFE
            </div>
            <div class="safe-sequence-box">
                <span>SAFE SEQUENCE</span>
                <strong>{" → ".join("P" + str(i) for i in request_sequence)}</strong>
            </div>
            <div class="explanation-panel">
                <strong>Decision: Grant the request</strong>
                <p>The system can still complete all processes safely.</p>
            </div>
        """
        request_title = "REQUEST APPROVED"
        request_description = "The tentative state is safe. The operating system can grant the resource request."
    else:
        request_result = """
            <div class="status-danger large-status">
                TENTATIVE STATE IS UNSAFE
            </div>
            <div class="explanation-panel">
                <strong>Decision: Reject the request</strong>
                <p>Although both initial checks passed, the tentative state does not have a safe sequence.</p>
                <p>Granting this request could leave the system in an unsafe state.</p>
            </div>
            <div class="rollback-box">
                <span>ROLLBACK INITIATED</span>
                <strong>ORIGINAL STATE RESTORED</strong>
                <p>The temporary resource changes are discarded.</p>
            </div>
        """
        request_title = "REQUEST REJECTED"
        request_description = "The tentative state fails the Safety Algorithm. The operating system must not grant this request."

    add_scene(
        "result",
        "banker_panel.png",
        "RESOURCE REQUEST / FINAL DECISION",
        request_title,
        request_description,
        request_result
        + f"""
        <div class="tentative-grid">
            <div class="tentative-card">
                <span>ORIGINAL AVAILABLE</span>
                <strong>{AVAILABLE}</strong>
            </div>
            <div class="tentative-card">
                <span>ORIGINAL P0 ALLOCATION</span>
                <strong>{ALLOCATION[0]}</strong>
            </div>
            <div class="tentative-card">
                <span>ORIGINAL P0 NEED</span>
                <strong>{NEED[0]}</strong>
            </div>
        </div>
        """
    )

    # LESSON COMPLETION / HANDOVER

    add_scene(
        "handover",
        "cockpit_main.png",
        "ALGORITHM TRAINING COMPLETE",
        "YOU KNOW THE BANKER'S ALGORITHM",
        "You have learned how to calculate Need, check the system state, find a safe sequence and evaluate a resource request.",
        """
        <div class="completion-grid">
            <div>✓ Allocation Matrix</div>
            <div>✓ Maximum Matrix</div>
            <div>✓ Available Resources</div>
            <div>✓ Need Matrix</div>
            <div>✓ Safety Algorithm</div>
            <div>✓ Safe Sequence</div>
            <div>✓ Resource Request</div>
        </div>

        <div class="hero-panel">
            <h2>MISSION KNOWLEDGE ACQUIRED</h2>
            <p>You are now ready to apply the algorithm to the spaceship's survival situation.</p>
            <div class="mission-tag">ALGORITHM LESSON COMPLETED</div>
        </div>
        """
    )

    # --------------------------------------------------------
    # FINAL SCENE - EMERGENCY ALERT
    # --------------------------------------------------------

    add_scene(
        "emergency",
        "emergency_alert.png",
        "CRITICAL WARNING / SHIP SYSTEM FAILURE",
        "EMERGENCY ALERT",
        "Warning! A critical malfunction has been detected. The spaceship is losing stability. All systems are entering emergency mode.",
        """
        <div class="emergency-panel">

            <div class="emergency-icon">⚠</div>

            <div class="emergency-status">
                CRITICAL SYSTEM FAILURE
            </div>

            <h2>SHIP CONTROL LOST</h2>

            <p>
                Multiple systems are malfunctioning.
                Navigation is offline. Power levels are unstable.
                Emergency protocols activated.
            </p>

            <div class="emergency-readings">
                <div>
                    <span>NAVIGATION</span>
                    <strong>OFFLINE</strong>
                </div>

                <div>
                    <span>POWER</span>
                    <strong>CRITICAL</strong>
                </div>

                <div>
                    <span>SHIP STATUS</span>
                    <strong>UNSTABLE</strong>
                </div>
            </div>

            <div class="emergency-countdown">
                <span>WARNING</span>
                <strong>IMPACT IMMINENT</strong>
            </div>

            <div class="crash-message">
                <h2>SIMULATION COMPLETE</h2>
                <p>YOUR SURVIVAL MISSION BEGINS NOW</p>

                <div class="mission-tag">
                    SURVIVAL MODE ACTIVATED
                </div>
            </div>

        </div>
        """
    )

    return scenes


# ------------------------------------------------------------
# 6. BUILD THE SCROLLING HTML EXPERIENCE
# ------------------------------------------------------------

def build_html(scenes):

    scenes_json = json.dumps(scenes)

    # LOAD CRASH SOUND AND CONVERT IT TO BASE64
    crash_sound_data = ""

    if CRASH_SOUND_PATH.exists():
        try:
            crash_sound_data = (
                "data:audio/mpeg;base64,"
                + base64.b64encode(
                    CRASH_SOUND_PATH.read_bytes()
                ).decode("utf-8")
            )
        except Exception:
            crash_sound_data = ""

    page = r"""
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
    color: white;
    font-family: 'Segoe UI', Arial, sans-serif;
}

#experience {
    height: 820px;
    width: 100%;
    overflow-y: auto;
    overflow-x: hidden;
    scroll-behavior: smooth;
    scrollbar-width: thin;
    scrollbar-color: #43caff #071525;
    background: #020914;
}

#stage {
    height: 820px;
    width: 100%;
    position: sticky;
    top: 0;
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
    transform: scale(1.05);
    transition: opacity 1s ease, transform 5s ease;
}

.background-layer.active {
    opacity: 1;
    transform: scale(1);
}

#shade {
    position: absolute;
    inset: 0;
    z-index: 1;
    background:
        linear-gradient(
            90deg,
            rgba(1, 8, 19, .94),
            rgba(1, 10, 22, .79) 55%,
            rgba(1, 9, 20, .62)
        ),
        linear-gradient(
            0deg,
            rgba(0,0,0,.25),
            transparent 40%
        );
    transition: background 1s ease;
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
    left: 50%;
    width: min(1120px, 94%);
    max-height: 710px;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 8px 16px 22px;
    transform: translate(-50%, -47%);
    text-align: center;
    opacity: 1;
    transition: opacity .35s ease, transform .35s ease;
    scrollbar-width: thin;
    scrollbar-color: #43caff transparent;
}

#content.fade-out {
    opacity: 0;
    transform: translate(-50%, -42%);
}

.eyebrow {
    color: #69dfff;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 4px;
    margin-bottom: 12px;
    text-shadow: 0 0 15px rgba(55,196,255,.5);
}

h1 {
    font-size: clamp(35px, 4.7vw, 61px);
    line-height: 1.05;
    letter-spacing: 1px;
    margin: 0 0 13px;
    font-weight: 900;
    color: white;
    text-shadow: 0 3px 20px rgba(0,0,0,.8);
}

.description {
    font-size: clamp(14px, 1.35vw, 17px);
    line-height: 1.6;
    color: #d9e9f5;
    max-width: 880px;
    margin: 0 auto 22px;
    text-shadow: 0 2px 10px #000;
}

#extra {
    width: 100%;
}

/* GENERAL PANELS */

.hero-panel {
    max-width: 680px;
    margin: 20px auto;
    padding: 24px;
    border: 1px solid rgba(99,215,255,.48);
    border-radius: 14px;
    background: rgba(4,29,50,.84);
    box-shadow: 0 0 30px rgba(48,175,235,.1);
}

.hero-symbol {
    color: #70dfff;
    font-size: 58px;
    text-shadow: 0 0 20px #42bfff;
}

.hero-panel h2 {
    color: #fff;
    font-size: 25px;
    margin: 8px 0;
}

.hero-panel p {
    color: #d7e8f4;
    font-size: 15px;
    line-height: 1.6;
}

.mission-tag {
    display: inline-block;
    margin-top: 12px;
    padding: 10px 17px;
    border: 1px solid rgba(94,211,255,.6);
    background: rgba(4,39,65,.76);
    color: #8ce3ff;
    letter-spacing: 2px;
    font-size: 11px;
    font-weight: 800;
    border-radius: 5px;
}

/* MATRIX */

.matrix-wrap {
    max-width: 850px;
    margin: 22px auto;
    overflow-x: auto;
    border: 1px solid rgba(89,202,255,.4);
    border-radius: 11px;
    background: rgba(3,20,36,.91);
}

.matrix {
    width: 100%;
    border-collapse: collapse;
    min-width: 470px;
}

.matrix th, .matrix td {
    padding: 13px 16px;
    text-align: center;
    border-bottom: 1px solid rgba(104,185,225,.16);
    font-size: 14px;
}

.matrix thead th {
    color: #71ddff;
    background: rgba(15,75,108,.65);
    font-size: 12px;
    letter-spacing: 1px;
}

.matrix tbody th {
    color: #dff4ff;
    text-align: left;
    white-space: nowrap;
}

.matrix td {
    color: #fff;
    font-size: 17px;
    font-weight: 800;
}

.matrix tr:last-child th,
.matrix tr:last-child td {
    border-bottom: none;
}

.matrix .highlight-row {
    background: rgba(45,161,211,.2);
}

/* EXPLANATION */

.explanation-panel {
    max-width: 850px;
    margin: 17px auto;
    padding: 17px 21px;
    border-left: 3px solid #59d3ff;
    border-radius: 5px;
    text-align: left;
    background: rgba(4,29,49,.85);
}

.explanation-panel strong {
    display: block;
    color: #79e1ff;
    margin-bottom: 8px;
    font-size: 15px;
}

.explanation-panel p {
    margin: 6px 0;
    color: #dceaf4;
    font-size: 13px;
    line-height: 1.55;
}

/* RESOURCE VECTORS */

.vector-box {
    display: inline-block;
    min-width: 245px;
    margin: 12px;
    padding: 15px 18px;
    border: 1px solid rgba(95,207,255,.45);
    border-radius: 11px;
    background: rgba(5,30,51,.88);
}

.vector-highlight {
    border-color: #63dfff;
    box-shadow: 0 0 20px rgba(65,191,255,.13);
}

.vector-label {
    color: #70dfff;
    font-size: 10px;
    font-weight: 900;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.vector-values {
    display: flex;
    justify-content: center;
    gap: 12px;
}

.vector-cell {
    min-width: 42px;
    padding: 9px;
    color: #fff;
    background: rgba(30,113,157,.42);
    border: 1px solid rgba(106,216,255,.35);
    border-radius: 6px;
    font-size: 20px;
    font-weight: 900;
}

.resource-explain-grid {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 15px;
    margin: 15px auto;
}

.mini-card {
    min-width: 160px;
    padding: 15px;
    background: rgba(4,29,49,.88);
    border: 1px solid rgba(91,207,255,.4);
    border-radius: 10px;
}

.mini-card span, .mini-card small {
    display: block;
    color: #8bdfff;
    font-size: 11px;
    letter-spacing: 2px;
}

.mini-card strong {
    display: block;
    font-size: 35px;
    margin: 7px;
}

/* FORMULAS AND CALCULATIONS */

.formula-box {
    max-width: 670px;
    margin: 20px auto;
    padding: 20px;
    background: rgba(5,42,69,.88);
    border: 1px solid rgba(97,214,255,.58);
    border-radius: 11px;
    box-shadow: 0 0 24px rgba(54,185,239,.1);
}

.formula-box span {
    display: block;
    color: #77dfff;
    font-size: 10px;
    font-weight: 900;
    letter-spacing: 3px;
    margin-bottom: 10px;
}

.formula-box strong {
    color: #fff;
    font-size: clamp(21px, 3vw, 32px);
}

.calculation-explanation {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
    margin: 20px auto;
}

.calc-part {
    padding: 18px;
    min-width: 190px;
    background: rgba(4,28,48,.91);
    border: 1px solid rgba(94,203,255,.4);
    border-radius: 10px;
}

.calc-part span {
    display: block;
    color: #6ddcff;
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 2px;
}

.calc-part strong {
    display: block;
    margin-top: 9px;
    font-size: 14px;
}

.calc-minus, .calc-equals {
    color: #76dcff;
    font-size: 28px;
    font-weight: 900;
}

.result-part {
    background: rgba(10,79,111,.75);
    border-color: #6bdfff;
}

.example-calculation {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
    margin: 20px auto;
}

.example-column {
    min-width: 180px;
    padding: 19px;
    background: rgba(4,30,50,.9);
    border: 1px solid rgba(96,208,255,.4);
    border-radius: 11px;
}

.example-column span {
    display: block;
    color: #73ddff;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.example-column strong {
    font-size: 27px;
}

.example-symbol {
    color: #77ddff;
    font-size: 30px;
    font-weight: 900;
}

.calculation-rows {
    display: flex;
    justify-content: center;
    gap: 12px;
    flex-wrap: wrap;
    margin: 20px auto;
}

.calculation-rows div {
    min-width: 170px;
    padding: 13px;
    background: rgba(4,30,50,.9);
    border: 1px solid rgba(96,208,255,.3);
    border-radius: 9px;
}

.calculation-rows span {
    display: block;
    color: #75dcff;
    font-size: 11px;
    letter-spacing: 2px;
}

.calculation-rows strong {
    display: block;
    font-size: 20px;
    margin-top: 6px;
}

.result-banner {
    max-width: 540px;
    margin: 18px auto;
    padding: 17px;
    color: #fff;
    font-size: 22px;
    font-weight: 900;
    border: 1px solid #6bdfff;
    border-radius: 9px;
    background: rgba(8,88,123,.76);
    box-shadow: 0 0 22px rgba(76,204,255,.12);
}

/* SAFETY ALGORITHM */

.safety-concepts {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    max-width: 850px;
    margin: 20px auto;
}

.safety-card {
    padding: 22px;
    border: 1px solid rgba(94,206,255,.42);
    border-radius: 12px;
    background: rgba(4,30,51,.9);
    text-align: left;
}

.safety-symbol {
    color: #72ddff;
    font-size: 36px;
    font-weight: 900;
}

.safety-card h3 {
    color: #fff;
    margin: 7px 0;
    font-size: 21px;
}

.safety-card p {
    color: #d5e5f0;
    font-size: 13px;
    line-height: 1.55;
}

.safety-card small {
    color: #78dfff;
    font-size: 11px;
}

.current-process {
    margin: 12px auto;
    padding: 17px;
    max-width: 600px;
    border: 1px solid rgba(99,213,255,.48);
    border-radius: 10px;
    background: rgba(4,32,54,.88);
}

.current-process span {
    color: #73dcff;
    font-size: 10px;
    font-weight: 900;
    letter-spacing: 3px;
}

.current-process h2 {
    margin: 8px 0;
    font-size: 26px;
}

.work-need-row {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
}

.subheading {
    color: #7bdefd;
    font-size: 14px;
    letter-spacing: 2px;
    margin: 22px auto 12px;
}

.comparison-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
    max-width: 850px;
    margin: 15px auto;
}

.comparison-card {
    padding: 15px 10px;
    border-radius: 9px;
    background: rgba(5,30,50,.9);
    border: 1px solid rgba(92,206,255,.3);
}

.comparison-card span {
    display: block;
    color: #75dfff;
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 2px;
}

.comparison-card strong {
    display: block;
    margin: 9px 0;
    font-size: 23px;
}

.comparison-card small {
    font-size: 11px;
    color: #d8e9f5;
}

.comparison-card.pass {
    border-color: rgba(64,224,167,.55);
    background: rgba(5,69,63,.5);
}

.comparison-card.fail {
    border-color: rgba(255,103,103,.55);
    background: rgba(82,23,30,.5);
}

/* STATUS */

.comparison-line {
    padding: 12px;
    margin: 10px 0;
    color: #fff;
    text-align: center;
    font-size: 23px;
    font-weight: 900;
    background: rgba(87,41,44,.5);
    border-radius: 7px;
}

.status-success, .status-danger {
    max-width: 700px;
    margin: 18px auto;
    padding: 13px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 900;
    letter-spacing: 1px;
}

.status-success {
    color: #9affd9;
    border: 1px solid rgba(69,231,169,.5);
    background: rgba(6,85,64,.65);
}

.status-danger {
    color: #ffb7b7;
    border: 1px solid rgba(255,111,111,.5);
    background: rgba(94,26,32,.65);
}

.large-status {
    font-size: 17px;
    padding: 17px;
}

/* FINISH STATUS */

.finish-grid {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 9px;
    margin: 20px auto;
}

.finish-item {
    min-width: 92px;
    padding: 11px;
    border-radius: 8px;
    border: 1px solid rgba(121,173,201,.3);
    background: rgba(4,26,44,.9);
}

.finish-item span, .finish-item strong {
    display: block;
}

.finish-item span {
    color: #c8e1ef;
    font-size: 12px;
    font-weight: 900;
}

.finish-item strong {
    color: #ffcf83;
    margin-top: 5px;
    font-size: 12px;
}

.finish-item.completed {
    border-color: rgba(68,226,166,.6);
    background: rgba(6,73,58,.6);
}

.finish-item.completed strong {
    color: #8affd2;
}

.finish-item.current {
    border-color: #71dfff;
    box-shadow: 0 0 14px rgba(79,204,255,.2);
}

/* EXECUTION */

.execution-success {
    max-width: 650px;
    margin: 18px auto;
    padding: 18px;
    background: rgba(5,65,56,.75);
    border: 1px solid rgba(83,234,175,.5);
    border-radius: 12px;
}

.success-symbol {
    color: #8affd2;
    font-size: 43px;
    font-weight: 900;
}

.execution-success h2 {
    margin: 5px;
    font-size: 25px;
}

.execution-success p {
    color: #9affd9;
    font-size: 11px;
    letter-spacing: 2px;
}

.release-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    max-width: 800px;
    margin: 15px auto;
}

.release-card {
    padding: 16px 10px;
    background: rgba(5,32,52,.9);
    border: 1px solid rgba(97,207,255,.4);
    border-radius: 9px;
}

.release-card span, .release-card small {
    display: block;
    color: #79dfff;
    font-size: 11px;
    letter-spacing: 1px;
}

.release-card strong {
    display: block;
    font-size: 21px;
    margin: 9px 0;
}

/* SAFE SEQUENCE */

.safe-sequence-box {
    max-width: 850px;
    margin: 20px auto;
    padding: 22px;
    border: 1px solid #70e4ff;
    border-radius: 12px;
    background: rgba(6,59,85,.8);
    box-shadow: 0 0 25px rgba(74,204,255,.14);
}

.safe-sequence-box span {
    display: block;
    color: #82e3ff;
    font-size: 11px;
    letter-spacing: 3px;
    margin-bottom: 13px;
}

.safe-sequence-box strong {
    font-size: clamp(23px, 4vw, 36px);
    letter-spacing: 2px;
}

/* REQUEST */

.request-main {
    max-width: 520px;
    margin: 18px auto;
    padding: 18px;
    border: 1px solid rgba(95,212,255,.55);
    border-radius: 10px;
    background: rgba(4,43,68,.88);
}

.request-main span {
    display: block;
    color: #76dfff;
    font-size: 11px;
    letter-spacing: 3px;
}

.request-main strong {
    display: block;
    font-size: 35px;
    margin-top: 8px;
}

.tentative-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    max-width: 900px;
    margin: 18px auto;
}

.tentative-card {
    padding: 16px 10px;
    border: 1px solid rgba(99,211,255,.4);
    border-radius: 9px;
    background: rgba(5,30,51,.9);
}

.tentative-card span {
    display: block;
    color: #75dfff;
    font-size: 10px;
    letter-spacing: 1px;
    font-weight: 900;
}

.tentative-card strong {
    display: block;
    margin-top: 9px;
    font-size: 21px;
}

.rollback-box {
    max-width: 650px;
    margin: 18px auto;
    padding: 19px;
    border: 1px solid rgba(255,145,111,.55);
    border-radius: 10px;
    background: rgba(83,37,28,.7);
}

.rollback-box span {
    color: #ffc09e;
    font-size: 11px;
    letter-spacing: 2px;
}

.rollback-box strong {
    display: block;
    font-size: 21px;
    margin: 9px;
}

.rollback-box p {
    color: #f1d8cd;
    font-size: 13px;
}

/* COMPLETION */

.completion-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
    max-width: 650px;
    margin: 18px auto;
}

.completion-grid div {
    padding: 12px;
    border: 1px solid rgba(84,223,173,.4);
    border-radius: 7px;
    background: rgba(5,66,53,.55);
    color: #a0ffda;
    font-size: 13px;
    font-weight: 800;
}

/* HUD */

#top-hud {
    position: absolute;
    z-index: 5;
    top: 19px;
    left: 25px;
    right: 25px;
    display: flex;
    justify-content: space-between;
    color: #b9d9eb;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    pointer-events: none;
}

#progress-wrap {
    position: absolute;
    z-index: 5;
    bottom: 22px;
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
    bottom: 35px;
    right: 28px;
    color: #d5efff;
    font-size: 11px;
    letter-spacing: 2px;
}

#scroll-hint {
    position: absolute;
    z-index: 5;
    bottom: 35px;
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

.step {
    height: 380px;
    pointer-events: none;
}

/* =========================================
   EMERGENCY ALERT EFFECTS
========================================= */

#stage.emergency-mode #shade {
    background:
        linear-gradient(
            90deg,
            rgba(45, 0, 5, .90),
            rgba(35, 0, 5, .68),
            rgba(45, 0, 5, .85)
        );
    animation: redAlert 1s infinite alternate;
}

#stage.emergency-mode .eyebrow {
    color: #ff6666;
    text-shadow: 0 0 15px red;
}

#stage.emergency-mode #top-hud {
    color: #ffb5b5;
}

#stage.emergency-mode #progress {
    background: #ff3939;
    box-shadow: 0 0 15px red;
}

.emergency-panel {
    max-width: 850px;
    margin: 18px auto;
    padding: 22px;
    border: 1px solid rgba(255, 55, 55, .75);
    border-radius: 14px;
    background: rgba(42, 5, 12, .90);
    box-shadow: 0 0 35px rgba(255, 0, 0, .25);
    animation: emergencyPulse 1.2s infinite alternate;
}

.emergency-icon {
    color: #ff3535;
    font-size: 65px;
    animation: warningFlash .65s infinite alternate;
    text-shadow: 0 0 25px red;
}

.emergency-status {
    color: #ff5555;
    font-weight: 900;
    letter-spacing: 4px;
    font-size: 13px;
    margin: 10px 0;
}

.emergency-panel h2 {
    color: #fff;
    font-size: clamp(25px, 4vw, 38px);
    margin: 12px 0;
}

.emergency-panel p {
    color: #ffdede;
    font-size: 14px;
    line-height: 1.6;
}

.emergency-readings {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 22px auto;
}

.emergency-readings div {
    padding: 16px 8px;
    border: 1px solid rgba(255, 75, 75, .5);
    background: rgba(100, 10, 20, .55);
    border-radius: 9px;
}

.emergency-readings span,
.emergency-readings strong {
    display: block;
}

.emergency-readings span {
    color: #ffaaaa;
    font-size: 10px;
    letter-spacing: 2px;
}

.emergency-readings strong {
    color: #ff5555;
    margin-top: 9px;
    font-size: 16px;
}

.emergency-countdown {
    margin: 20px auto;
    padding: 17px;
    border: 1px solid #ff4444;
    background: rgba(150, 0, 0, .35);
    border-radius: 8px;
    animation: warningFlash .8s infinite alternate;
}

.emergency-countdown span {
    display: block;
    color: #ffaaaa;
    font-size: 11px;
    letter-spacing: 3px;
}

.emergency-countdown strong {
    display: block;
    color: #fff;
    font-size: 24px;
    margin-top: 8px;
}

.crash-message {
    margin: 24px auto 5px;
    padding: 22px;
    border-top: 1px solid rgba(255, 100, 100, .5);
    animation: revealCrash 2s ease forwards;
}

.crash-message h2 {
    color: #8ce3ff;
}

.crash-message p {
    color: #fff;
    letter-spacing: 2px;
    font-weight: 800;
}

@keyframes warningFlash {
    from {
        opacity: .45;
        filter: brightness(.8);
    }
    to {
        opacity: 1;
        filter: brightness(1.6);
    }
}

@keyframes emergencyPulse {
    from {
        box-shadow: 0 0 15px rgba(255, 0, 0, .12);
    }
    to {
        box-shadow: 0 0 38px rgba(255, 0, 0, .4);
    }
}

@keyframes revealCrash {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes redAlert {
    from {
        box-shadow: inset 0 0 40px rgba(255, 0, 0, .15);
    }
    to {
        box-shadow: inset 0 0 100px rgba(255, 0, 0, .65);
    }
}

#stage.emergency-shake {
    animation: shipShake .12s infinite;
}

@keyframes shipShake {
    0%   { transform: translate(0, 0); }
    25%  { transform: translate(-3px, 2px); }
    50%  { transform: translate(3px, -2px); }
    75%  { transform: translate(-2px, -1px); }
    100% { transform: translate(2px, 2px); }
}

/* CRASH FADE */

#stage.crash-fade #content {
    animation: crashFade 2.5s ease forwards;
}

#stage.crash-fade .background-layer {
    filter: brightness(.15) saturate(.3);
    transition: filter 2.5s ease;
}

#stage.crash-fade #shade {
    background: #000;
    transition: background 2.5s ease;
}

@keyframes crashFade {
    0% {
        opacity: 1;
        transform: translate(-50%, -47%) scale(1);
    }
    35% {
        opacity: .8;
        transform: translate(-50%, -47%) scale(1.02);
    }
    100% {
        opacity: 0;
        transform: translate(-50%, -47%) scale(.96);
    }
}

/* FINAL SURVIVAL SCREEN */

#stage.survival-complete #shade {
    background: rgba(0, 8, 18, .96);
}

#stage.survival-complete #content {
    animation: survivalReveal 1.5s ease forwards;
}

#stage.survival-complete .eyebrow {
    color: #78e4ff;
}

#stage.survival-complete h1 {
    color: #8ce3ff;
    text-shadow: 0 0 25px rgba(76, 210, 255, .6);
}

@keyframes survivalReveal {
    from {
        opacity: 0;
        transform: translate(-50%, -40%);
    }
    to {
        opacity: 1;
        transform: translate(-50%, -47%);
    }
}

/* RESPONSIVE */

@media(max-width: 700px) {

    #content {
        width: 96%;
        max-height: 690px;
        padding: 8px;
    }

    .safety-concepts {
        grid-template-columns: 1fr;
    }

    .comparison-grid {
        grid-template-columns: repeat(3, 1fr);
        gap: 6px;
    }

    .comparison-card {
        padding: 10px 5px;
    }

    .comparison-card strong {
        font-size: 17px;
    }

    .release-grid, .tentative-grid {
        gap: 6px;
    }

    .release-card, .tentative-card {
        padding: 10px 5px;
    }

    .release-card strong, .tentative-card strong {
        font-size: 15px;
    }

    .matrix th, .matrix td {
        padding: 9px;
    }

    .vector-box {
        min-width: 205px;
        margin: 7px;
    }

    #top-hud {
        left: 12px;
        right: 12px;
        font-size: 8px;
    }

    #scroll-hint {
        left: 13px;
    }

    .emergency-readings {
        grid-template-columns: 1fr;
    }
}

@media(max-width: 430px) {

    .comparison-grid {
        grid-template-columns: 1fr;
    }

    .release-grid, .tentative-grid {
        grid-template-columns: 1fr;
    }

    .completion-grid {
        grid-template-columns: 1fr;
    }

    .safe-sequence-box strong {
        font-size: 20px;
    }
}

</style>
</head>

<body>

<div id="experience">

    <div id="stage">

        <div id="bgOne" class="background-layer active"></div>
        <div id="bgTwo" class="background-layer"></div>

        <div id="shade"></div>
        <div id="stars"></div>

        <div id="top-hud">
            <span>DEADLOCK ESCAPE</span>
            <span>ALGORITHM TRAINING // SYSTEM ONLINE</span>
        </div>

        <div id="content">
            <div class="eyebrow" id="eyebrow"></div>
            <h1 id="title"></h1>
            <p class="description" id="description"></p>
            <div id="extra"></div>
        </div>

        <div id="scroll-hint">SCROLL TO CONTINUE ↓</div>
        <div id="counter"></div>

        <div id="progress-wrap">
            <div id="progress"></div>
        </div>

    </div>

    <div id="steps"></div>

</div>

<script>

const scenes = __SCENES__;
const STEP_HEIGHT = 380;

const experience = document.getElementById("experience");
const content = document.getElementById("content");
const stage = document.getElementById("stage");

const bgOne = document.getElementById("bgOne");
const bgTwo = document.getElementById("bgTwo");

const steps = document.getElementById("steps");

let activeIndex = -1;
let activeLayer = 1;
let sceneTimer = null;
let scrollFrame = null;
let emergencyTimers = [];

// CRASH SOUND DATA
const crashSoundUrl = "__CRASH_SOUND__";

let crashAudio = null;


scenes.forEach(() => {
    const step = document.createElement("div");
    step.className = "step";
    steps.appendChild(step);
});


// STAR PARTICLES

const stars = document.getElementById("stars");

for (let i = 0; i < 65; i++) {

    const star = document.createElement("div");

    star.className = "star";
    star.style.left = Math.random() * 100 + "%";
    star.style.top = Math.random() * 100 + "%";
    star.style.animationDelay = Math.random() * 3 + "s";

    stars.appendChild(star);
}


// BACKGROUND TRANSITION

function setBackground(scene, immediate = false) {

    const nextLayer = activeLayer === 1 ? bgTwo : bgOne;
    const oldLayer = activeLayer === 1 ? bgOne : bgTwo;

    nextLayer.style.backgroundImage = scene.image
        ? `url("${scene.image}")`
        : "linear-gradient(135deg, #06192e, #020914)";

    if (immediate) {
        bgOne.classList.remove("active");
        bgTwo.classList.remove("active");
    } else {
        oldLayer.classList.remove("active");
    }

    nextLayer.classList.add("active");

    activeLayer = activeLayer === 1 ? 2 : 1;
}


// CLEAR EMERGENCY TIMERS

function clearEmergencyTimers() {

    emergencyTimers.forEach(timer => clearTimeout(timer));
    emergencyTimers = [];

}


// EMERGENCY SEQUENCE

function startEmergencySequence(index) {

    clearEmergencyTimers();

    // PLAY CRASH SOUND WHEN EMERGENCY ALERT APPEARS

    if (crashAudio) {
        crashAudio.pause();
        crashAudio.currentTime = 0;
    }

    if (crashSoundUrl) {
        crashAudio = new Audio(crashSoundUrl);
        crashAudio.volume = 1.0;

        crashAudio.play().catch(error => {
            console.warn(
                "Crash sound playback was blocked:",
                error
            );
        });
    }

    stage.classList.remove(
        "emergency-mode",
        "emergency-shake",
        "crash-fade",
        "survival-complete"
    );

    stage.classList.add("emergency-mode");

    // First: red warning lights.
    // After 2 seconds: ship starts shaking.

    emergencyTimers.push(
        setTimeout(() => {

            if (activeIndex !== index) return;

            stage.classList.add("emergency-shake");

        }, 2000)
    );

    // After 5 seconds: stronger malfunction effect.

    emergencyTimers.push(
        setTimeout(() => {

            if (activeIndex !== index) return;

            stage.classList.remove("emergency-shake");

            void stage.offsetWidth;

            stage.classList.add("emergency-shake");

        }, 5000)
    );

    // After 8 seconds: crash fade begins.

    emergencyTimers.push(
        setTimeout(() => {

            if (activeIndex !== index) return;

            stage.classList.remove("emergency-shake");

            stage.classList.add("crash-fade");

        }, 8000)
    );

    // After 10.5 seconds: reveal final survival screen.

    emergencyTimers.push(
        setTimeout(() => {

            if (activeIndex !== index) return;

            stage.classList.remove("crash-fade");
            stage.classList.remove("emergency-mode");

            stage.classList.add("survival-complete");

            document.getElementById("eyebrow").textContent =
                "MISSION TRANSITION / SURVIVAL PROTOCOL";

            document.getElementById("title").textContent =
                "SIMULATION COMPLETE";

            document.getElementById("description").textContent =
                "The training simulation has ended. The spaceship has crashed. Your real survival mission begins now.";

            document.getElementById("extra").innerHTML = `
                <div class="hero-panel survival-final-panel">

                    <div class="hero-symbol">🚀</div>

                    <h2>SURVIVAL MODE ACTIVATED</h2>

                    <p>
                        The training phase is over.
                        You now have full control of the spaceship.
                        Your next mission is to survive.
                    </p>

                    <div class="mission-tag">
                        ENTERING SURVIVAL MODE
                    </div>

                </div>
            `;

            document.getElementById("scroll-hint").textContent =
                "SIMULATION ENDED";

        }, 10500)
    );

}


// SHOW SCENE

function showScene(index, immediate = false) {

    index = Math.max(0, Math.min(index, scenes.length - 1));

    if (index === activeIndex && !immediate) {
        return;
    }

    activeIndex = index;

    const scene = scenes[index];

    clearTimeout(sceneTimer);
    clearEmergencyTimers();

    stage.classList.remove(
        "emergency-mode",
        "emergency-shake",
        "crash-fade",
        "survival-complete"
    );

    function updateContent() {

        setBackground(scene, immediate);

        document.getElementById("eyebrow").textContent =
            scene.eyebrow;

        document.getElementById("title").textContent =
            scene.title;

        document.getElementById("description").textContent =
            scene.description;

        document.getElementById("extra").innerHTML =
            scene.extra;

        document.getElementById("counter").textContent =
            String(index + 1).padStart(2, "0") +
            " / " +
            String(scenes.length).padStart(2, "0");

        document.getElementById("progress").style.width =
            ((index + 1) / scenes.length * 100) + "%";

        content.classList.remove("fade-out");

        content.scrollTop = 0;

        if (scene.kind === "emergency") {
            startEmergencySequence(index);
        }

    }

    if (immediate) {

        updateContent();

    } else {

        content.classList.add("fade-out");

        sceneTimer = setTimeout(updateContent, 300);

    }

}


// SCROLL DETECTION

function updateActiveScene() {

    const position = experience.scrollTop;

    const index = Math.floor(
        (position + 30) / STEP_HEIGHT
    );

    showScene(index);
}


experience.addEventListener("scroll", () => {

    if (scrollFrame) {
        cancelAnimationFrame(scrollFrame);
    }

    scrollFrame = requestAnimationFrame(
        updateActiveScene
    );

});


// INITIAL SCENE

bgOne.style.backgroundImage = scenes[0].image
    ? `url("${scenes[0].image}")`
    : "linear-gradient(135deg, #06192e, #020914)";

showScene(0, true);

</script>

</body>
</html>
"""

    return (
        page
        .replace("__SCENES__", scenes_json)
        .replace("__CRASH_SOUND__", crash_sound_data)
    )


# ------------------------------------------------------------
# 7. MAIN LESSON FUNCTION
# ------------------------------------------------------------

def show_algorithm_lesson():

    scenes = build_scenes()

    required_backgrounds = [
        "cockpit_main.png",
        "resource_panel.png",
        "banker_panel.png",
        "emergency_alert.png"
    ]

    missing = [
        name
        for name in required_backgrounds
        if not (BACKGROUND_DIR / name).exists()
    ]

    if missing:
        st.warning(
            "Some background images are missing: "
            + ", ".join(missing)
        )

    page = build_html(scenes)

    components.html(
        page,
        height=835,
        scrolling=False
    )


# ------------------------------------------------------------
# 8. DIRECT RUN FOR TESTING
# ------------------------------------------------------------

if __name__ == "__main__":

    st.set_page_config(
        page_title="Deadlock Escape - Algorithm Lesson",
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

    show_algorithm_lesson()
