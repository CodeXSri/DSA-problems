def prod(arr):
  p=1
  for i in range(len(arr)):
     p*=arr[i]
  return p

A=[]
n= int(input("Enter the size of the List/Array: "))
for i in range(n):
   numbers =int(input("enter the {i} element: "))
   A.append(numbers)
print(A)

for i in range(len(A)):
  if prod(A[:i]) == prod(A[i+1:]):
     print(f"The index at which the product of the left and right elements are equal is: {i}")