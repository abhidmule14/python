letters = ['a', 'b', 'c']

for letter in letters:
    print(letter)

print()

for letter in enumerate(letters):
    print(letter)
# provides a tuple
print()

for index, letter in enumerate(letters):  # By using list unpacking
    print(index, letter)

print()

for letter in enumerate(letters):
    print(letter[0], letter[1])
