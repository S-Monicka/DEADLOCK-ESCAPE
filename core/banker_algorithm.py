
def calculate_need(maximum, allocation):
    need = []

    for i in range(len(maximum)):
        row = []

        for j in range(len(maximum[i])):
            value = maximum[i][j] - allocation[i][j]
            row.append(value)

        need.append(row)

    return need

def check_available_resources(request, available):
    for i in range(len(request)):
        if request[i] > available[i]:
            return False

    return True

def is_request_valid(request, need):
    for i in range(len(request)):
        if request[i] > need[i]:
            return False

    return True

def find_safe_sequence(available, allocation, need):
    work = available.copy()

    finished = [False] * len(allocation)

    safe_sequence = []

    while len(safe_sequence) < len(allocation):

        found = False

        for i in range(len(allocation)):

            if not finished[i]:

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

def check_safety(available, allocation, maximum):
    need = calculate_need(maximum, allocation)

    safe_sequence = find_safe_sequence(
        available,
        allocation,
        need
    )

    if safe_sequence is not None:
        return True

    return False

def check_resource_request(process_id, request, available, allocation, maximum):

    # Check whether the process exists
    if process_id < 0 or process_id >= len(allocation):
        return False, available.copy(), [row.copy() for row in allocation], None

    # Calculate the remaining need
    need = calculate_need(maximum, allocation)

    # Check whether request is valid
    if not is_request_valid(request, need[process_id]):
        return False, available.copy(), [row.copy() for row in allocation], None

    # Check whether resources are available
    if not check_available_resources(request, available):
        return False, available.copy(), [row.copy() for row in allocation], None

    # Create temporary copies
    new_available = available.copy()
    new_allocation = [row.copy() for row in allocation]

    # Temporarily allocate resources
    for j in range(len(request)):
        new_available[j] -= request[j]
        new_allocation[process_id][j] += request[j]

    # Check whether the new state is safe
    new_need = calculate_need(maximum, new_allocation)

    safe_sequence = find_safe_sequence(
        new_available,
        new_allocation,
        new_need
    )

    if safe_sequence is not None:
        return True, new_available, new_allocation, safe_sequence

    # Reject unsafe request
    return False, available.copy(), [row.copy() for row in allocation], None
