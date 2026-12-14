
import time

# ============================================================
# DEADLOCK ESCAPE
# MEMBER 3 - GAME EVENTS, EMERGENCY AND RESULTS
# ============================================================

TIME_LIMIT = 420
MAX_STABILITY = 100

CORRECT_PROCESS_POINTS = 100
CORRECT_EMERGENCY_POINTS = 200
MISSION_COMPLETION_POINTS = 300
WRONG_DECISION_PENALTY = 25

EMERGENCY_PROCESS_ID = 0
EMERGENCY_PROCESS = "P0"
EMERGENCY_REQUEST = [3, 3, 2]

MAX_MISTAKES = 3


# ------------------------------------------------------------
# 1. GAME STATE
# ------------------------------------------------------------

def create_game_state():
    return {
        "start_time": None,
        "stability": MAX_STABILITY,
        "score": 0,
        "status": "RUNNING",
        "history": [],
        "emergency_triggered": False,
        "emergency_resolved": False,
        "mistakes": 0
    }


def start_game(state):
    state["start_time"] = time.monotonic()
    state["stability"] = MAX_STABILITY
    state["score"] = 0
    state["status"] = "RUNNING"
    state["history"] = []
    state["emergency_triggered"] = False
    state["emergency_resolved"] = False
    state["mistakes"] = 0
    return state


# ------------------------------------------------------------
# 2. TIMER
# ------------------------------------------------------------

def get_time_left(state):
    if state.get("start_time") is None:
        return TIME_LIMIT

    elapsed = int(time.monotonic() - state["start_time"])
    return max(0, TIME_LIMIT - elapsed)


def update_game_status(state):
    if state["status"] != "RUNNING":
        return state["status"]

    if state["stability"] <= 0:
        state["stability"] = 0
        state["status"] = "FAILED"

    elif state.get("mistakes", 0) >= MAX_MISTAKES:
        state["status"] = "FAILED"

    elif get_time_left(state) <= 0:
        state["status"] = "FAILED"

    return state["status"]


def reduce_time(state, seconds=10):
    if state["status"] != "RUNNING":
        return

    if state.get("start_time") is not None:
        state["start_time"] -= seconds


# ------------------------------------------------------------
# 3. STABILITY AND SCORE
# ------------------------------------------------------------

def reduce_stability(state, amount=5):
    if state["status"] != "RUNNING":
        return

    state["stability"] = max(0, state["stability"] - amount)
    update_game_status(state)


def add_points(state, points):
    state["score"] = max(0, state.get("score", 0) + points)


def record_decision(state, decision, is_correct, points=0):
    """
    Records a player decision.

    Correct decision:
        Awards the specified points.

    Incorrect decision:
        -25 points
        -5 stability
        -10 seconds
        Increases mistake count.

    Third incorrect decision:
        Immediate mission failure.
    """

    if state["status"] != "RUNNING":
        return False

    state.setdefault("history", [])
    state.setdefault("mistakes", 0)

    state["history"].append({
        "decision": decision,
        "correct": is_correct
    })

    if is_correct:

        add_points(state, points)

    else:

        state["mistakes"] += 1

        add_points(state, -WRONG_DECISION_PENALTY)

        reduce_stability(state, 5)

        reduce_time(state, 10)

        # Third mistake immediately ends the mission.
        if state["mistakes"] >= MAX_MISTAKES:

            state["status"] = "FAILED"

    update_game_status(state)

    return is_correct


def record_process_result(state, process_name, is_correct):

    return record_decision(
        state,
        f"Process: {process_name}",
        is_correct,
        CORRECT_PROCESS_POINTS
    )


# ------------------------------------------------------------
# 4. EMERGENCY EVENT
# ------------------------------------------------------------

def create_emergency_event(completed_process):
    """
    Emergency appears after P1 or P3 is successfully completed.
    """

    if completed_process in ("P1", "P3"):
        return {
            "process": EMERGENCY_PROCESS,
            "request": EMERGENCY_REQUEST.copy(),
            "message": (
                "Navigation is requesting emergency resources. "
                "Commander, evaluate the request carefully!"
            )
        }

    return None


def trigger_emergency(state):
    if state["emergency_triggered"]:
        return

    state["emergency_triggered"] = True
    state["emergency_resolved"] = False


# ------------------------------------------------------------
# 5. SAFETY CHECK THAT EXCLUDES COMPLETED PROCESSES
# ------------------------------------------------------------

def check_safety_with_completed(
    available,
    allocation,
    maximum,
    completed
):
    """
    Runs the Banker's safety algorithm while excluding processes
    that have already completed.

    This is important because completed processes have their
    Allocation rows set to zero by Member 2.
    """

    work = available.copy()
    finished = completed.copy()

    safe_sequence = []

    need = []

    for i in range(len(maximum)):
        row = []

        for j in range(len(maximum[i])):
            row.append(maximum[i][j] - allocation[i][j])

        need.append(row)

    while not all(finished):

        found = False

        for i in range(len(allocation)):

            if finished[i]:
                continue

            can_finish = True

            for j in range(len(work)):
                if need[i][j] > work[j]:
                    can_finish = False
                    break

            if can_finish:

                for j in range(len(work)):
                    work[j] += allocation[i][j]

                finished[i] = True
                safe_sequence.append(i)
                found = True

        if not found:
            return None

    return safe_sequence


# ------------------------------------------------------------
# 6. TEST EMERGENCY REQUEST
# ------------------------------------------------------------

def evaluate_emergency_request(
    available,
    allocation,
    maximum,
    completed
):
    """
    Checks the request using temporary copies.

    The request must pass:
    1. Request <= Need
    2. Request <= Available
    3. Resulting state must be safe

    The original game state is never modified.
    """

    request = EMERGENCY_REQUEST.copy()
    process_id = EMERGENCY_PROCESS_ID

    temporary_available = available.copy()

    temporary_allocation = [
        row.copy() for row in allocation
    ]

    temporary_maximum = [
        row.copy() for row in maximum
    ]

    temporary_completed = completed.copy()

    # Check Request <= Need
    need = [
        [
            temporary_maximum[i][j] -
            temporary_allocation[i][j]
            for j in range(len(temporary_available))
        ]
        for i in range(len(temporary_allocation))
    ]

    for j in range(len(request)):
        if request[j] > need[process_id][j]:
            return False, None

    # Check Request <= Available
    for j in range(len(request)):
        if request[j] > temporary_available[j]:
            return False, None

    # Tentatively allocate resources
    for j in range(len(request)):
        temporary_available[j] -= request[j]
        temporary_allocation[process_id][j] += request[j]

    # Check safety without including completed processes
    safe_sequence = check_safety_with_completed(
        temporary_available,
        temporary_allocation,
        temporary_maximum,
        temporary_completed
    )

    if safe_sequence is None:
        return False, None

    return True, safe_sequence


# ------------------------------------------------------------
# 7. HANDLE EMERGENCY DECISION
# ------------------------------------------------------------

def handle_emergency_decision(state, player_decision, request_is_safe):
    """
    Handles ACCEPT or REJECT for the emergency request.

    Correct choice:
        ACCEPT if safe.
        REJECT if unsafe.

    Incorrect choice:
        Applies the standard mistake penalties.

    Accepting an unsafe request:
        Causes immediate critical failure.
    """

    if state["status"] != "RUNNING":
        return False

    correct_choice = "ACCEPT" if request_is_safe else "REJECT"

    is_correct = player_decision == correct_choice

    record_decision(
        state,
        f"Emergency request: {player_decision}",
        is_correct,
        CORRECT_EMERGENCY_POINTS
    )

    state["emergency_resolved"] = True

    # Approving an unsafe request causes immediate critical failure.
    if player_decision == "ACCEPT" and not request_is_safe:

        state["stability"] = 0
        state["status"] = "FAILED"

    update_game_status(state)

    return is_correct


# ------------------------------------------------------------
# 8. MISSION COMPLETION
# ------------------------------------------------------------

def complete_mission(state):

    if update_game_status(state) == "RUNNING":

        add_points(state, MISSION_COMPLETION_POINTS)
        state["status"] = "SUCCESS"

    return state["status"]


def apply_critical_failure(state):
    state["stability"] = 0
    state["status"] = "FAILED"


# ------------------------------------------------------------
# 9. DECISION SUMMARY
# ------------------------------------------------------------

def get_decision_summary(state):

    history = state.get("history", [])

    correct = sum(
        1 for item in history
        if item["correct"]
    )

    wrong = len(history) - correct

    return {
        "total": len(history),
        "correct": correct,
        "wrong": wrong,
        "mistakes": state.get("mistakes", wrong),
        "score": state.get("score", 0)
    }


# ------------------------------------------------------------
# 10. RESULT SCREEN
# ------------------------------------------------------------

def show_result_screen(state):

    import streamlit as st

    summary = get_decision_summary(state)

    st.markdown("---")
    st.header("📊 MISSION REPORT")

    if state["status"] == "SUCCESS":
        st.success(
            "🚀 MISSION SUCCESS — The spaceship survived!"
        )

    elif state["status"] == "FAILED":
        st.error(
            "🚨 MISSION FAILED — The spaceship could not be saved."
        )

    else:
        st.info("Mission is still in progress.")
        return

    col1, col2, col3 = st.columns(3)

    col1.metric("FINAL SCORE", summary["score"])
    col2.metric("CORRECT DECISIONS", summary["correct"])
    col3.metric("WRONG DECISIONS", summary["wrong"])

    st.metric("FINAL STABILITY", f'{state["stability"]}%')

    st.subheader("Decision History")

    if not state.get("history"):
        st.write("No decisions recorded.")

    for number, item in enumerate(state.get("history", []), 1):

        if item["correct"]:
            st.success(f'{number}. {item["decision"]} — Correct')
        else:
            st.error(f'{number}. {item["decision"]} — Incorrect')
