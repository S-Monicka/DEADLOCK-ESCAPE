
from survival_game.process_decisions import is_process_eligible, execute_process

available = [2, 2, 2]

allocation = [
    [1, 0, 1],
    [1, 1, 0],
    [2, 0, 1],
    [0, 1, 1],
    [1, 0, 0]
]

maximum = [
    [5, 3, 2],
    [2, 2, 1],
    [4, 1, 2],
    [1, 2, 2],
    [3, 2, 1]
]

completed = [False, False, False, False, False]

print("P0 Eligible:", is_process_eligible(
    0, available, allocation, maximum, completed
))

print("P1 Eligible:", is_process_eligible(
    1, available, allocation, maximum, completed
))

from survival_game.process_decisions import execute_process

print("\nBefore execution:")
print("Available:", available)

success, available, allocation, completed = execute_process(
    1, available, allocation, maximum, completed
)

print("\nAfter P1 execution:")
print("Success:", success)
print("Available:", available)
print("Completed:", completed)
print("\nTrying to execute P1 again:")

success, available, allocation, completed = execute_process(
    1, available, allocation, maximum, completed
)

print("Success:", success)
print("Available:", available)

print("\nTrying to execute P3:")

success, available, allocation, completed = execute_process(
    3, available, allocation, maximum, completed
)

print("Success:", success)
print("Available:", available)
print("Completed:", completed)

print("\nChecking P0 eligibility after P1 and P3:")

print("P0 Eligible:", is_process_eligible(
    0, available, allocation, maximum, completed
))

print("\nTrying to execute P4:")

success, available, allocation, completed = execute_process(
    4, available, allocation, maximum, completed
)

print("Success:", success)
print("Available:", available)
print("Completed:", completed)

print("\nChecking P0 eligibility again:")
print("P0 Eligible:", is_process_eligible(
    0, available, allocation, maximum, completed
))

print("\nTrying to execute P0:")

success, available, allocation, completed = execute_process(
    0, available, allocation, maximum, completed
)

print("Success:", success)
print("Available:", available)


print("\nTrying to execute P2:")

success, available, allocation, completed = execute_process(
    2, available, allocation, maximum, completed
)

print("Success:", success)
print("Available:", available)
print("Completed:", completed)
print("\nFinal allocation matrix:")
for row in allocation:
    print(row)

print("\nFinal completed status:")
print(completed)

print("\nFinal available resources:")
print(available)

print("\nTesting invalid process IDs:")

print("Invalid ID -1:", is_process_eligible(
    -1, available, allocation, maximum, completed
))

print("Invalid ID 5:", is_process_eligible(
    5, available, allocation, maximum, completed
))
