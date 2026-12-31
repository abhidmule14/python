numbers = [1, 2, 3]

first, second, third = numbers
# no of variables on left hand side should be same as no of iteams in list

# line no three is same as
# first = numbers[0]
# second = numbers[1]
# third = numbers[2]

x = [1, 2, 3, 4, 5, 6, 7, 8]
one, two, three, *other = x

print(one)
print(two)
print(three)
print(other)
