# creating a list

a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(a)

print()
# access list elements

print(a[0])
print(a[8])

print()
# negative indexing

print(a[-9])
print(a[-1])

print()
# change in element list
a[0] = 10
print(a)
a[0] = 1

print()
# append element (adds element to last of list )
a.append(10)
print(a)

print()
# insert element
a.insert(6, 9)
print(a)

print()
# remove element (removes the first element of same kind)
a.remove(9)
print(a)

print()
# pop element
a.pop()  # removes last element , also we can add index to it
print(a)

# length of list
print()
print(len(a))

# sum of list
print()
print(sum(a))
