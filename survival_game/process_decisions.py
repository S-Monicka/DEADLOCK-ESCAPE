
import streamlit as st

from core.banker_algorithm import (
    calculate_need,
    check_available_resources
)


# ==========================================================
# DEADLOCK ESCAPE
# MEMBER 2 - PROCESS DECISION AND EXECUTION
# ==========================================================

RESOURCE_NAMES = ["CPU", "Memory", "Devices"]

PROCESS_NAMES = [
    "Navigation",
    "Oxygen Control",
    "Engine",
    "Communication",
    "Life Support"
]


# ==========================================================
# 1. VALIDATE GAME STATE
# ==========================================================

def validate_game_state(available, allocation, maximum, completed):

    if not isinstance(available, list):
        return False

    if not isinstance(allocation, list):
        return False

    if not isinstance(maximum, list):
        return False

    if not isinstance(completed, list):
        return False

    process_count = len(allocation)

    if process_count == 0:
        return False

    if len(maximum) != process_count:
        return False

    if len(completed) != process_count:
        return False

    if len(available) != 3:
        return False

    for row in allocation:
        if len(row) != len(available):
            return False

    for row in maximum:
        if len(row) != len(available):
            return False

    for value in available:
        if not isinstance(value, int) or value < 0:
            return False

    for i in range(process_count):
        if not isinstance(completed[i], bool):
            return False

        for j in range(len(available)):
            if not isinstance(allocation[i][j], int):
                return False

            if not isinstance(maximum[i][j], int):
                return False

            if allocation[i][j] < 0:
                return False

            if maximum[i][j] < allocation[i][j]:
                return False

    return True


# ==========================================================
# 2. CHECK WHETHER A PROCESS IS ELIGIBLE
# ==========================================================

def is_process_eligible(
    process_id,
    available,
    allocation,
    maximum,
    completed
):

    if not isinstance(process_id, int) or isinstance(process_id, bool):
        return False

    if not validate_game_state(
        available, allocation, maximum, completed
    ):
        return False

    if process_id < 0 or process_id >= len(allocation):
        return False

    if completed[process_id]:
        return False

    need = calculate_need(maximum, allocation)

    return check_available_resources(
        need[process_id],
        available
    )


# ==========================================================
# 3. IDENTIFY WHICH RESOURCES ARE INSUFFICIENT
# ==========================================================

def get_insufficient_resources(
    process_id,
    available,
    allocation,
    maximum
):

    need = calculate_need(maximum, allocation)

    insufficient = []

    for j in range(len(available)):

        if need[process_id][j] > available[j]:

            insufficient.append({
                "resource": RESOURCE_NAMES[j],
                "required": need[process_id][j],
                "available": available[j]
            })

    return insufficient


# ==========================================================
# 4. RELEASE ALLOCATED RESOURCES
# ==========================================================

def release_resources(process_id, available, allocation):

    for j in range(len(available)):

        available[j] += allocation[process_id][j]

    allocation[process_id] = [0] * len(available)

    return available


# ==========================================================
# 5. EXECUTE SELECTED PROCESS
# ==========================================================

def execute_process(
    process_id,
    available,
    allocation,
    maximum,
    completed
):

    # Preserve the original state if anything goes wrong.
    original_available = available
    original_allocation = allocation
    original_completed = completed

    if not isinstance(process_id, int) or isinstance(process_id, bool):
        return (
            False,
            original_available,
            original_allocation,
            original_completed
        )

    if not validate_game_state(
        available, allocation, maximum, completed
    ):
        return (
            False,
            original_available,
            original_allocation,
            original_completed
        )

    if process_id < 0 or process_id >= len(allocation):
        return (
            False,
            original_available,
            original_allocation,
            original_completed
        )

    if not is_process_eligible(
        process_id,
        available,
        allocation,
        maximum,
        completed
    ):
        return (
            False,
            original_available,
            original_allocation,
            original_completed
        )

    # Work on copies so failed operations cannot
    # accidentally change the original game state.
    new_available = available.copy()

    new_allocation = [
        row.copy() for row in allocation
    ]

    new_completed = completed.copy()

    # Release the process's allocated resources.
    new_available = release_resources(
        process_id,
        new_available,
        new_allocation
    )

    # Mark process as completed.
    new_completed[process_id] = True

    return (
        True,
        new_available,
        new_allocation,
        new_completed
    )


# ==========================================================
# 6. GENERATE DECISION FEEDBACK
# ==========================================================

def get_process_feedback(
    process_id,
    available,
    allocation,
    maximum,
    completed
):

    if not isinstance(process_id, int) or isinstance(process_id, bool):
        return {
            "success": False,
            "message": "Invalid process selection."
        }

    if not validate_game_state(
        available, allocation, maximum, completed
    ):
        return {
            "success": False,
            "message": "The current resource data is invalid."
        }

    if process_id < 0 or process_id >= len(allocation):
        return {
            "success": False,
            "message": "The selected process does not exist."
        }

    process_name = PROCESS_NAMES[process_id]

    if completed[process_id]:
        return {
            "success": False,
            "message": f"{process_name} has already been restored."
        }

    need = calculate_need(maximum, allocation)

    if not check_available_resources(
        need[process_id], available
    ):

        insufficient = get_insufficient_resources(
            process_id,
            available,
            allocation,
            maximum
        )

        details = []

        for item in insufficient:
            details.append(
                f"{item['resource']}: "
                f"requires {item['required']}, "
                f"available {item['available']}"
            )

        return {
            "success": False,
            "message": (
                f"{process_name} cannot execute yet. "
                + "; ".join(details)
                + ". Wait until sufficient resources are available."
            )
        }

    return {
        "success": True,
        "message": (
            f"{process_name} is eligible! "
            "All required resources are available. "
            "The system can safely execute this process."
        )
    }


# ==========================================================
# 7. PROCESS DECISION HISTORY
# ==========================================================

def record_process_decision(
    process_id,
    success,
    message
):

    if "survival_decision_history" not in st.session_state:
        st.session_state.survival_decision_history = []

    process_name = (
        PROCESS_NAMES[process_id]
        if isinstance(process_id, int)
        and 0 <= process_id < len(PROCESS_NAMES)
        else "Unknown Process"
    )

    st.session_state.survival_decision_history.append({
        "type": "PROCESS",
        "process": process_name,
        "success": success,
        "message": message
    })


# ==========================================================
# 8. COMPLETE PROCESS DECISION HANDLER
# ==========================================================

def handle_process_decision(
    process_id,
    available,
    allocation,
    maximum,
    completed
):

    feedback = get_process_feedback(
        process_id,
        available,
        allocation,
        maximum,
        completed
    )

    if not feedback["success"]:

        record_process_decision(
            process_id,
            False,
            feedback["message"]
        )

        return (
            False,
            available,
            allocation,
            completed,
            feedback["message"]
        )

    success, new_available, new_allocation, new_completed = (
        execute_process(
            process_id,
            available,
            allocation,
            maximum,
            completed
        )
    )

    if success:

        message = (
            f"{PROCESS_NAMES[process_id]} restored successfully! "
            "Its allocated resources have been released back "
            "to the Available pool."
        )

        record_process_decision(
            process_id,
            True,
            message
        )

        return (
            True,
            new_available,
            new_allocation,
            new_completed,
            message
        )

    message = "Process execution failed. The resource state was not changed."

    record_process_decision(
        process_id,
        False,
        message
    )

    return (
        False,
        available,
        allocation,
        completed,
        message
    )


# ==========================================================
# 9. GET CURRENT PROCESS STATUS
# ==========================================================

def get_process_status(
    available,
    allocation,
    maximum,
    completed
):

    if not validate_game_state(
        available, allocation, maximum, completed
    ):
        return []

    need = calculate_need(maximum, allocation)

    process_status = []

    for i in range(len(allocation)):

        if completed[i]:
            status = "COMPLETED"

        elif check_available_resources(need[i], available):
            status = "READY"

        else:
            status = "WAITING"

        process_status.append({
            "process_id": i,
            "name": PROCESS_NAMES[i],
            "allocation": allocation[i].copy(),
            "maximum": maximum[i].copy(),
            "need": need[i].copy(),
            "status": status
        })

    return process_status
