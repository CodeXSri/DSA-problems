# Find the Index Where Left and Right Products Are Equal
# Problem statement: Find an index where the product of all elements
# to its left equals the product of all elements to its right.
# Exclude the element at that index from both products.
# Assume the array contains positive integers greater than zero.
# A = [4, 3, 5, 2, 6]
# Ans: 2
A = [4, 3, 5, 2, 6]
n=len(A)
for i in range(n):
  left_pro=1
  right_pro=1
  for j in range(i):
    left_pro *= A[j]
  for k in range(i+1,n):
    right_pro *= A[k]
  if left_pro == right_pro:
     print(i)