# Find the Longest Subarray with Equal Numbers of 0s and 1s
# Problem statement: Given an array containing only 0 and 1,
# find the length of the longest contiguous subarray containing
# an equal number of zeros and ones.
# Example: [0, 1, 0, 0, 1, 1, 0]
# Output: 6
array = [0, 1, 0, 0, 1, 1, 0]
longest = 0
for i in range(len(array)):
  zeros = 0
  ones = 0
  for j in range(i, len(array)):
    if array[j] == 0:
      zeros += 1
    else:
      ones += 1

    if zeros == ones:
      length = j - i + 1
      if length > longest:
        longest =   length

print(longest)


#2nd example
array = [0, 1, 0, 0, 0, 1, 0]
longest = 0
for i in range(len(array)):
  zeros = 0
  ones = 0
  for j in range(i, len(array)):
    if array[j] == 0:
      zeros += 1
    else:
      ones += 1

    if zeros == ones:
      length = j - i + 1
      if length > longest:
        longest =   length

print(longest)