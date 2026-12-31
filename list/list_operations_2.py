# loop through list
a = [1, 2, 3, 4, 5]
for i in a:
    print(i)

print()
# list concatenation
b = [6, 7, 8, 9]

c = a + b

print(c)

# List comprehension
f = [x*x for x in a]
print(f)

# check elements in list
print()
g = [10, 20, 30, 40, 50]
print(20 in g)
print(60 in g)

# arrange elements in sequence
h = [344, 223, 123, 456, 22, 34, 11, 33, 6, 7, 5, 12]
h.sort()
print(h)
