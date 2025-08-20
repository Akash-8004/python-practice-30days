# 🧠 Problem: Find Numbers with All Unique Digits
# Input:
# A list of integers entered by the user, separated by commas.

# Goal:
# From the list, print only those numbers that contain all unique digits (i.e., no repeated digits in that number).

# ✅ Example:
# Input:

# Enter numbers: 123,112,456,989,120
# Output:

# Numbers with all unique digits: [123, 456, 120]

# from collections import Counter
# list_pur = [str(num.strip()) for num in input("Enter numbers: ").split(",")]

# Unique_dig = []
# for x in list_pur:
#     list_count = Counter(x)
#     if any(value > 1 for value in list_count.values()):
#         pass
#     else:
#         Unique_dig.append(x)

# print(Unique_dig)



# Enter numbers: 112, 1234, 1223, 9981, 4455, 1010
# Output:

# Numbers with exactly one digit repeated once: [112, 1223, 9981]
from collections import Counter
list_pur = [str(num.strip()) for num in input("Enter numbers: ").split(",")]

Unique_dig = []
for x in list_pur:
    list_count = Counter(x)
    count = sum(1 for value in list_count.values() if value>1)
    if count == 1:
        Unique_dig.append(x)

print(f"Numbers with exactly one digit repeated once: {Unique_dig}")