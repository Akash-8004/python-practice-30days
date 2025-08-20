# 🧩 Challenge: Find the Second Largest Number
# 🧾 Task:
# Write a Python program that:

# Accepts a list of integers from the user (separated by commas).

# Converts them to a list of integers.

# Finds and prints the second largest number in that list.

# If there is no second largest (e.g., only one unique number), print a friendly message.


intergers = input("Enter intergers seperated by commas: ")

int_pure = intergers.strip().split(",")
int_list = []
for x in int_pure:
    int_list.append(int(x))
print(int_list)
int_list.sort()
print(int_list[len(int_list)-2])
print(int_list)