#  List is a more general sequence object that allows the individual items to be of different types.
# The items stored in the list are separated with a comma (,) and enclosed within square brackets [].
# Use slice [:] operators to access the data of the list. The concatenation operator (+) and
# repetition operator (*) works with the list in the same way as they were working with the strings.

A = [1, "hi", "python", 2]
print(A)

letters = ['a', 'b', 'c', 'd']
zeroes = [0]*5
combined = zeroes + letters
print(combined)

matrix = [[0, 1], [2, 3]]
print(matrix)

# to create a list using list function

numbers = list(range(20))
print(numbers)
chars = list("Hello World")
print(chars)
