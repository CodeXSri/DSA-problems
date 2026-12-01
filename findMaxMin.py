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

# Find Minimum and Maximum Using Divide and Conquer
# Problem Statement:
# Given an array of integers, find the minimum and maximum elements
# using the Divide and Conquer approach.
#
# Approach:
# 1. Divide the array into two halves.
# 2. Recursively find the minimum and maximum of each half.
# 3. Compare the results from both halves.
# 4. Return the overall minimum and maximum.
#
# Example:
# Input:  [12, 5, 8, 20, 3, 15]
# Output:
# Minimum: 3
# Maximum: 20
#
# Constraints:
# - Do not use built-in min() or max() functions.

def find_min_max(arr, low, high):
    if low == high:
        return arr[low], arr[low]

    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        return arr[high], arr[low]

    mid = (low + high) // 2

    left_min, left_max = find_min_max(arr, low, mid)
    right_min, right_max = find_min_max(arr, mid + 1, high)

    minimum = left_min if left_min < right_min else right_min
    maximum = left_max if left_max > right_max else right_max

    return minimum, maximum


array = [12, 5, 8, 20, 3, 15]

if array:
    minimum, maximum = find_min_max(array, 0, len(array) - 1)
    print("Minimum:", minimum)
    print("Maximum:", maximum)
else:
    print("Array is empty")
