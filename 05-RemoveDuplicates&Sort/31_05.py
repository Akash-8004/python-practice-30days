# 🧠 Day 5 Problem: Remove Duplicates & Sort
# ✅ Task:
# Write a Python program that:

# Takes a list of integers from the user (comma-separated).

# Removes all duplicate values.

# Sorts the numbers in ascending order.

# Prints the cleaned-up list.

intgers = input("Enter inters seperated by commas: ")

# int_list = [int(x.strip()) for x in intgers.split(",")]


# new_list = []

# for items in int_list:
#     if items not in new_list:
#         new_list.append(items)

# new_list.sort()
# print(new_list)
# # print(int_list)

print(intgers)

int_list = [int(x.strip()) for x in intgers.split(",")]
print(int_list)
uni_sorted = sorted(set(int_list))

print(uni_sorted)
# print(int(x.strip()) for x in uni_sorted)

# print(sorted(uniq_set))