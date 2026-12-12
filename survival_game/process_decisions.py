
from core.banker_algorithm import calculate_need, check_available_resources


def is_process_eligible(process_id, available, allocation, maximum, completed):

    # Check whether the process ID is valid
    if process_id < 0 or process_id >= len(allocation):
        return False

    # Check whether the process is already completed
    if completed[process_id]:
        return False

    # Calculate remaining resources needed
    need = calculate_need(maximum, allocation)

    # Check whether enough resources are available
    return check_available_resources(need[process_id], available)


def release_resources(process_id, available, allocation):

    # Release allocated resources
    for j in range(len(available)):
        available[j] += allocation[process_id][j]

    # Reset the completed process's allocation
    allocation[process_id] = [0] * len(available)

    return available


def execute_process(process_id, available, allocation, maximum, completed):

    # Check whether the process can execute
    if not is_process_eligible(
        process_id, available, allocation, maximum, completed
    ):
        return False, available, allocation, completed

    # Release resources
    available = release_resources(
        process_id, available, allocation
    )

    # Mark process as completed
    completed[process_id] = True

    return True, available, allocation, completed

