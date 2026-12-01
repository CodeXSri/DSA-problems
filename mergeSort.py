# Merge Sort
# Problem Statement:
# Given an array of integers, sort the array in ascending order
# using the Merge Sort algorithm.
#
# Merge Sort follows the Divide and Conquer approach:
# 1. Divide the array into two halves.
# 2. Recursively sort both halves.
# 3. Merge the two sorted halves into one sorted array.
#
# Example:
# Input:  [38, 27, 43, 3, 9, 82, 10]
# Output: [3, 9, 10, 27, 38, 43, 82]
#
# Constraints:
# - The array may contain positive, negative, or duplicate integers.
# - Do not use Python's built-in sort() or sorted() functions.


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


array = [38, 27, 43, 3, 9, 82, 10]
print(merge_sort(array))
