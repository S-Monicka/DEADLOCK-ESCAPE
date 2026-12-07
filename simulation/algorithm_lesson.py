
import streamlit as st
import pandas as pd
from pathlib import Path


# ==================================================
# DEADLOCK ESCAPE
# SIMULATION MEMBER B - ALGORITHM LESSON
# ==================================================

# --------------------------------------------------
# 1. PROJECT DATA
# Resource order: CPU, Memory, Devices
# --------------------------------------------------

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


# --------------------------------------------------
# 2. CALCULATE NEED MATRIX
# Need = Maximum - Allocation
# --------------------------------------------------

def calculate_need(maximum, allocation):

    need = []

    for i in range(len(maximum)):
        row = []

        for j in range(len(maximum[i])):
            row.append(maximum[i][j] - allocation[i][j])

        need.append(row)

    return need


NEED = calculate_need(MAXIMUM, ALLOCATION)


# --------------------------------------------------
# 3. ASSET PATHS AND CHARACTER DISPLAY
# Character images are optional.
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CHARACTER_FOLDER = (
    PROJECT_ROOT / "assets" / "character" / "expressions"
)


def show_operator(expression="talking", width=170):

    image_path = CHARACTER_FOLDER / f"operator_{expression}.png"

    # Use talking image as fallback if the requested
    # expression has not been added yet.

    if not image_path.exists():

        image_path = CHARACTER_FOLDER / "operator_talking.png"

    if image_path.exists():

        st.image(str(image_path), width=width)


# --------------------------------------------------
# 4. MATRIX DISPLAY FUNCTION
# --------------------------------------------------

def display_matrix(matrix, row_names, column_names):

    dataframe = pd.DataFrame(
        matrix,
        index=row_names,
        columns=column_names
    )

    st.dataframe(
        dataframe,
        use_container_width=True
    )


# --------------------------------------------------
# 5. SAFETY ALGORITHM FUNCTION
# Used to check whether a state is safe.
# --------------------------------------------------

def safety_check(available, allocation, need):

    work = available.copy()

    finish = [False] * len(allocation)

    safe_sequence = []

    while len(safe_sequence) < len(allocation):

        found_process = False

        for i in range(len(allocation)):

            if finish[i]:
                continue

            can_execute = all(
                need[i][j] <= work[j]
                for j in range(len(work))
            )

            if can_execute:

                for j in range(len(work)):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(i)
                found_process = True

                break

        if not found_process:
            break

    is_safe = all(finish)

    return is_safe, safe_sequence, work, finish


# --------------------------------------------------
# 6. BUILD INTERACTIVE SAFETY STEPS
# --------------------------------------------------

def build_safety_steps():

    execution_order = [1, 2, 3, 4, 0]

    work = AVAILABLE.copy()
    finish = [False] * len(PROCESSES)

    steps = []

    # Initial check: P0 cannot execute.
    steps.append({
        "type": "check",
        "process": 0,
        "work": work.copy(),
        "finish": finish.copy()
    })

    # Follow the selected safe sequence.
    for process_index in execution_order:

        current_need = NEED[process_index]

        can_execute = all(
            current_need[j] <= work[j]
            for j in range(len(RESOURCES))
        )

        if not can_execute:
            raise ValueError(
                f"The selected sequence is unsafe at {PROCESSES[process_index]}"
            )

        # Add a check step.
        steps.append({
            "type": "check",
            "process": process_index,
            "work": work.copy(),
            "finish": finish.copy()
        })

        # Calculate Work after process completion.
        updated_work = [
            work[j] + ALLOCATION[process_index][j]
            for j in range(len(RESOURCES))
        ]

        finish[process_index] = True

        # Add an execution step.
        steps.append({
            "type": "execute",
            "process": process_index,
            "work": work.copy(),
            "updated_work": updated_work.copy(),
            "finish": finish.copy()
        })

        work = updated_work

    return steps, execution_order


SAFETY_STEPS, EXECUTION_ORDER = build_safety_steps()


# ==================================================
# MAIN LESSON FUNCTION
# ==================================================

def show_algorithm_lesson():

    # --------------------------------------------------
    # INTRODUCTION
    # --------------------------------------------------

    st.title("DEADLOCK ESCAPE")
    st.header("Banker's Algorithm - Interactive Lesson")

    col1, col2 = st.columns([1, 3])

    with col1:
        show_operator("talking", width=160)

    with col2:
        st.write(
            "Welcome to the Algorithm Lesson! "
            "In this section, we will learn how the "
            "Banker's Algorithm prevents unsafe resource allocation."
        )

    st.divider()


    # --------------------------------------------------
    # SECTION 1: ALLOCATION MATRIX
    # --------------------------------------------------

    st.subheader("1. Allocation Matrix")

    st.write(
        "The Allocation Matrix shows the resources "
        "currently allocated to each process."
    )

    display_matrix(ALLOCATION, PROCESSES, RESOURCES)

    st.divider()


    # --------------------------------------------------
    # SECTION 2: MAXIMUM MATRIX
    # --------------------------------------------------

    st.subheader("2. Maximum Matrix")

    st.write(
        "The Maximum Matrix shows the maximum number "
        "of resources each process may require."
    )

    display_matrix(MAXIMUM, PROCESSES, RESOURCES)

    st.divider()


    # --------------------------------------------------
    # SECTION 3: AVAILABLE RESOURCES
    # --------------------------------------------------

    st.subheader("3. Available Resources")

    st.write(
        "Available represents the number of resources "
        "that are currently free in the system."
    )

    available_df = pd.DataFrame(
        [AVAILABLE],
        columns=RESOURCES,
        index=["Available"]
    )

    st.dataframe(
        available_df,
        use_container_width=True
    )

    st.divider()


    # --------------------------------------------------
    # SECTION 4: NEED MATRIX
    # --------------------------------------------------

    st.subheader("4. Calculating the Need Matrix")

    st.markdown(
        """
        The Need Matrix represents the additional resources
        required by each process to complete execution.

        **Formula:**

        `Need = Maximum - Allocation`
        """
    )

    # Example 1
    st.markdown("### Example 1: P0 - Navigation")

    st.write("Maximum:", MAXIMUM[0])
    st.write("Allocation:", ALLOCATION[0])

    st.markdown(
        """
        **Calculation:**

        - CPU: 5 - 1 = 4
        - Memory: 3 - 0 = 3
        - Devices: 2 - 1 = 1
        """
    )

    st.success("Need for P0 = [4, 3, 1]")

    # Example 2
    st.markdown("### Example 2: P1 - Oxygen Control")

    st.write("Maximum:", MAXIMUM[1])
    st.write("Allocation:", ALLOCATION[1])

    st.markdown(
        """
        **Calculation:**

        - CPU: 2 - 1 = 1
        - Memory: 2 - 1 = 1
        - Devices: 1 - 0 = 1
        """
    )

    st.success("Need for P1 = [1, 1, 1]")

    # Complete Need Matrix
    st.markdown("### Complete Need Matrix")

    st.write(
        "The same calculation is performed for every process."
    )

    display_matrix(NEED, PROCESSES, RESOURCES)

    st.divider()


    # --------------------------------------------------
    # SECTION 5: SAFETY ALGORITHM EXPLANATION
    # --------------------------------------------------

    st.subheader("5. Understanding the Safety Algorithm")

    st.markdown(
        """
        The Safety Algorithm checks whether all processes
        can finish execution in a particular order.

        **Two important data structures:**

        **1. Work**
        - Represents the resources currently available.
        - Initially, Work = Available.

        **2. Finish**
        - A Boolean array that tracks process completion.
        - Initially, every value is False.

        **Main condition:**

        `Need[i] <= Work`

        When a process satisfies this condition:

        1. The process is allowed to execute.
        2. Its allocated resources are released.
        3. Work is updated using:

           `Work = Work + Allocation[i]`

        4. Finish[i] becomes True.

        If every Finish value becomes True, the system
        is in a safe state.
        """
    )

    st.divider()


    # --------------------------------------------------
    # SECTION 6: INTERACTIVE SAFETY SIMULATION
    # --------------------------------------------------

    st.subheader("6. Let's Find the Safe Sequence!")

    st.write(
        "Follow the algorithm step by step. "
        "Press Next Step to see how the system checks "
        "and executes each process."
    )

    if "safety_step" not in st.session_state:
        st.session_state.safety_step = 0

    current_step = st.session_state.safety_step

    # Restart button
    if st.button("Restart Safety Simulation"):

        st.session_state.safety_step = 0
        st.rerun()

    # --------------------------------------------------
    # DISPLAY CURRENT STEP
    # --------------------------------------------------

    if current_step < len(SAFETY_STEPS):

        step = SAFETY_STEPS[current_step]

        process_index = step["process"]
        process_name = PROCESSES[process_index]

        current_need = NEED[process_index]
        current_work = step["work"]
        current_finish = step["finish"]

        st.markdown(f"### Step {current_step + 1}")

        # Character expression
        if step["type"] == "check":

            can_execute = all(
                current_need[j] <= current_work[j]
                for j in range(len(RESOURCES))
            )

            expression = "thinking" if can_execute else "worried"

        else:
            expression = "happy"

        col1, col2 = st.columns([1, 3])

        with col1:
            show_operator(expression, width=150)

        with col2:
            st.markdown(f"**Current Process:** {process_name}")
            st.markdown(f"**Need:** `{current_need}`")
            st.markdown(f"**Work:** `{current_work}`")

        # --------------------------------------------------
        # CHECK STEP
        # --------------------------------------------------

        if step["type"] == "check":

            st.info(
                f"Checking whether {process_name} can execute."
            )

            comparison_data = []

            for j in range(len(RESOURCES)):

                need_value = current_need[j]
                work_value = current_work[j]

                comparison_data.append({
                    "Resource": RESOURCES[j],
                    "Need": need_value,
                    "Work": work_value,
                    "Calculation": (
                        f"{need_value} <= {work_value}"
                    ),
                    "Result": (
                        "Satisfied"
                        if need_value <= work_value
                        else "Not Satisfied"
                    )
                })

            comparison_df = pd.DataFrame(comparison_data)

            st.dataframe(
                comparison_df,
                use_container_width=True,
                hide_index=True
            )

            can_execute = all(
                current_need[j] <= current_work[j]
                for j in range(len(RESOURCES))
            )

            if can_execute:

                st.success(
                    f"{process_name} can execute because "
                    "all resource requirements are satisfied."
                )

            else:

                st.error(
                    f"{process_name} cannot execute yet. "
                    "At least one resource requirement is greater than Work."
                )

        # --------------------------------------------------
        # EXECUTION STEP
        # --------------------------------------------------

        elif step["type"] == "execute":

            st.success(
                f"{process_name} has completed execution!"
            )

            updated_work = step["updated_work"]

            st.markdown("### Releasing Allocated Resources")

            release_data = []

            for j in range(len(RESOURCES)):

                release_data.append({
                    "Resource": RESOURCES[j],
                    "Previous Work": current_work[j],
                    "Released Allocation": ALLOCATION[process_index][j],
                    "Calculation": (
                        f"{current_work[j]} + "
                        f"{ALLOCATION[process_index][j]} "
                        f"= {updated_work[j]}"
                    ),
                    "Updated Work": updated_work[j]
                })

            release_df = pd.DataFrame(release_data)

            st.dataframe(
                release_df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown(
                f"**Updated Work:** `{updated_work}`"
            )

            st.info(
                f"Finish[{process_name.split(' - ')[0]}] = True"
            )

        # --------------------------------------------------
        # FINISH ARRAY
        # --------------------------------------------------

        st.markdown("### Current Finish Array")

        finish_df = pd.DataFrame({
            "Process": PROCESSES,
            "Finish": current_finish
        })

        st.dataframe(
            finish_df,
            use_container_width=True,
            hide_index=True
        )

        completed_count = sum(current_finish)

        st.progress(
            completed_count / len(PROCESSES)
        )

        st.caption(
            f"{completed_count} out of {len(PROCESSES)} "
            "processes completed."
        )

        # --------------------------------------------------
        # NEXT STEP BUTTON
        # --------------------------------------------------

        if st.button("Next Step ➜"):

            st.session_state.safety_step += 1
            st.rerun()

    # --------------------------------------------------
    # FINAL RESULT
    # --------------------------------------------------

    else:

        st.balloons()

        st.success(
            "All processes have completed successfully!"
        )

        st.markdown("### Final Safe Sequence")

        safe_sequence = [
            PROCESSES[i].split(" - ")[0]
            for i in EXECUTION_ORDER
        ]

        st.markdown(
            " → ".join(safe_sequence)
        )

        st.markdown("### Final Work")

        final_work = [7, 4, 5]

        final_work_df = pd.DataFrame(
            [final_work],
            columns=RESOURCES,
            index=["Final Work"]
        )

        st.dataframe(
            final_work_df,
            use_container_width=True
        )

        st.markdown("### Final Finish Array")

        final_finish_df = pd.DataFrame({
            "Process": PROCESSES,
            "Finish": [True] * len(PROCESSES)
        })

        st.dataframe(
            final_finish_df,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            "All Finish values are True. "
            "Therefore, the system is in a SAFE STATE."
        )


    st.divider()


    # --------------------------------------------------
    # SECTION 7: RESOURCE REQUEST DEMONSTRATION
    # --------------------------------------------------

    st.subheader("7. Resource Request Demonstration")

    st.write(
        "Let's see what happens when a process requests "
        "additional resources."
    )

    st.markdown("### P0 - Navigation requests [2, 1, 1]")

    request = [2, 1, 1]

    st.write("Request:", request)
    st.write("P0 Need:", NEED[0])
    st.write("Available:", AVAILABLE)

    request_data = []

    for j in range(len(RESOURCES)):

        request_data.append({
            "Resource": RESOURCES[j],
            "Request": request[j],
            "Need": NEED[0][j],
            "Available": AVAILABLE[j],
            "Request <= Need": request[j] <= NEED[0][j],
            "Request <= Available": request[j] <= AVAILABLE[j]
        })

    request_df = pd.DataFrame(request_data)

    st.dataframe(
        request_df,
        use_container_width=True,
        hide_index=True
    )

    request_within_need = all(
        request[j] <= NEED[0][j]
        for j in range(len(RESOURCES))
    )

    request_available = all(
        request[j] <= AVAILABLE[j]
        for j in range(len(RESOURCES))
    )

    if request_within_need and request_available:

        st.success(
            "The request passes both initial checks."
        )

        # Create temporary copies.
        # Original matrices remain unchanged.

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

        st.markdown("### Tentative State")

        st.write(
            "**Tentative Available:**",
            tentative_available
        )

        st.write(
            "**Tentative P0 Allocation:**",
            tentative_allocation[0]
        )

        st.write(
            "**Tentative P0 Need:**",
            tentative_need[0]
        )

        # Check the tentative state.
        is_safe, sequence, final_work, final_finish = safety_check(
            tentative_available,
            tentative_allocation,
            tentative_need
        )

        if is_safe:

            st.success(
                "The tentative state is safe. "
                "The request can be granted."
            )

            st.write(
                "Safe sequence:",
                " → ".join(
                    PROCESSES[i].split(" - ")[0]
                    for i in sequence
                )
            )

        else:

            st.error(
                "The tentative state is unsafe. "
                "The request must be rejected."
            )

            st.warning(
                "The system rolls back to its original state. "
                "The temporary changes are not applied."
            )

    else:

        st.error(
            "The request fails the initial resource checks "
            "and cannot be granted."
        )

    st.divider()

    st.caption(
        "DEADLOCK ESCAPE | Banker’s Algorithm Teaching Simulation"
    )


# ==================================================
# RUN MODULE DIRECTLY FOR TESTING
# ==================================================

if __name__ == "__main__":

    st.set_page_config(
        page_title="Deadlock Escape - Algorithm Lesson",
        page_icon="🚀",
        layout="wide"
    )

    show_algorithm_lesson()
