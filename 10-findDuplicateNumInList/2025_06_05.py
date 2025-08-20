from collections import Counter

# 🧠 Challenge: Find All Duplicate Numbers in a List
# 🔧 Task:
# Ask the user to enter a list of integers separated by commas.

# Your program should identify which numbers appear more than once.

# Print the list of duplicate numbers (no repeats in the result).

# ✅ Example:
# Input:

# Enter numbers separated by commas: 4, 2, 7, 2, 3, 7, 1, 2
# Output:


# Duplicate numbers: [2, 7]

# integers = input("Enter numbers separated by commas: ")
# integers_list = [int(x.strip()) for x in integers.split(",")]

# integers_list_count = Counter(integers_list)
# dupli = []
# for key in integers_list_count.keys():
#     if integers_list_count[key]>1:
#         dupli.append(key)
   
# print(f"Duplicate numbers: {sorted(set(dupli))}")
# # # print(integers_list_count)


integers = input("Enter numbers separated by commas: ")
integers_list = [int(x.strip()) for x in integers.split(",")]

dict = {}

for num in integers_list:
    if num in dict:
        dict[num] += 1
    else:
        dict[num] = 1


dupl_li = []
for num in dict:
    if dict[num]>1:
        dupl_li.append(num)

print(f"Duplicate numbers: {sorted(set(dupl_li))}")