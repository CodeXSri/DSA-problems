"""
Answer Multiple Range-Sum Queries
Problem statement: Given an array and several queries,
each containing a starting index L and ending index R,
calculate the sum of elements from index L to index R, inclusive.
Example: Array [3, 5, 2, 8, 4]
- Query L = 1, R = 3 → 15
- Query L = 0, R = 2 → 10

"""
def sum(arr,L,R):
  a=0
  for i in range(L,R+1):
    a+=arr[i]
  return a

a =[3, 5, 2, 8, 4]
l =1
r =3
print(sum(a,l,r))
print(sum(a,0,2))