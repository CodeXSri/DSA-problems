arr = [3, 5, 2, 8, 4]
prefix = [0]
for x in arr:
  prefix.append(prefix[-1] + x)

print(prefix)
def range_sum(L, R):
  return prefix[R + 1] - prefix[L]

print(range_sum(1, 3))
print(range_sum(0, 2))