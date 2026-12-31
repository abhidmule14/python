iteams = [("Product1", 10), ("Product2", 9), ("Product3 ", 12)]


def sort_iteam(iteam):
    return iteam[1]


iteams.sort(key=sort_iteam)
# Before comparing the items, apply this function to each item and use its returned value for sorting.
print(iteams)
