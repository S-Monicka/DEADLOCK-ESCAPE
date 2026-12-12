
from banker_algorithm import calculate_need, check_available_resources, is_request_valid, find_safe_sequence, check_safety, check_resource_request


maximum = [
    [5, 3, 2],
    [2, 2, 1],
    [4, 1, 2],
    [1, 2, 2],
    [3, 2, 1]
]

allocation = [
    [1, 0, 1],
    [1, 1, 0],
    [2, 0, 1],
    [0, 1, 1],
    [1, 0, 0]
]

result = calculate_need(maximum, allocation)

print("Need Matrix:")
for row in result:
    print(row)

from banker_algorithm import check_available_resources

available = [2, 2, 2]

request1 = [2, 1, 1]
request2 = [3, 1, 1]

print("Request 1:", check_available_resources(request1, available))
print("Request 2:", check_available_resources(request2, available))

need_p0 = [4, 3, 1]

request1 = [2, 1, 1]
request2 = [5, 1, 1]

print("Valid request:", is_request_valid(request1, need_p0))
print("Invalid request:", is_request_valid(request2, need_p0))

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

need = calculate_need(maximum, allocation)

result = find_safe_sequence(available, allocation, need)

print("Safe Sequence:")

if result is not None:
    print(" -> ".join("P" + str(i) for i in result))
else:
    print("No safe sequence")

print("System Safety:", check_safety(
    available,
    allocation,
    maximum
))

print("\nTesting Resource Request")

original_available = [2, 2, 2]

original_allocation = [
    [1, 0, 1],
    [1, 1, 0],
    [2, 0, 1],
    [0, 1, 1],
    [1, 0, 0]
]

request = [2, 1, 1]

accepted, new_available, new_allocation, sequence = check_resource_request(
    0,
    request,
    original_available,
    original_allocation,
    maximum
)

print("Request Accepted:", accepted)
print("Available:", new_available)
print("Safe Sequence:", sequence)

print("Original Available:", original_available)
print("Original Allocation:", original_allocation)

print("\nTesting Accepted Request")

accepted, new_available, new_allocation, sequence = check_resource_request(
    1,
    [1, 0, 0],
    original_available,
    original_allocation,
    maximum
)

print("Request Accepted:", accepted)
print("New Available:", new_available)
print("New Allocation:", new_allocation)
print("Safe Sequence:", sequence)
