# print 2 4 6 8 We have 4 even numbers

for x in range(2, 10, 2):
    print(x)
print("We have four even numbers")


print()

# OR

count = 0
for x in range(1, 10):
    if x % 2 == 0:
        print(x)
        count = count+1

print(f"We have {count} even numbers")
