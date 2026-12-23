import copy

a = [[1, 2], [3, 4]]
b = a.copy()            # shallow copy
c = copy.deepcopy(a)    # deep copy

b[0].append(99)
print(a)                # [[1, 2, 99], [3, 4]]  (inner list shared with b)
print(c)                # [[1, 2], [3, 4]]      (deep copy, unaffected)

print(a[0] is b[0])     # True
print(a[0] is c[0])     # False