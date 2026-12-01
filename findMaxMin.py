# Find Minimum and Maximum in an Array
# Problem Statement:
# Given an array of integers, find the minimum and maximum elements.
#
# Example:
# Input:  [12, 5, 8, 20, 3, 15]
# Output:
# Minimum: 3
# Maximum: 20
#
# Constraints:
# - The array may contain positive, negative, or duplicate integers.
# - Do not use built-in min() or max() functions.
# - Handle an empty array appropriately.

def find_min_max(arr):
    if not arr:
        return None, None

    minimum = maximum = arr[0]

    for num in arr[1:]:
        if num < minimum:
            minimum = num

        if num > maximum:
            maximum = num

    return minimum, maximum


array = [12, 5, 8, 20, 3, 15]

minimum, maximum = find_min_max(array)

print("Minimum:", minimum)
print("Maximum:", maximum)
