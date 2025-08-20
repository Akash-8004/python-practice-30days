# 🧩 Challenge: Find the Most Frequent Character
# 🧾 Task:
# Write a Python program that:

# Takes a string input from the user.

# Ignores case (treat uppercase and lowercase as the same).

# Counts how many times each character appears.

# Prints the character that appears the most and how many times.
#string =   Suppose I have Method A that I want to stub
#Most frequent character: l (3 times)


inp = input("Enter string: ").lower()
inp_no_spa = inp.replace(" ", "")

count = {}

for char in inp_no_spa:
    count[char] = count.get(char, 0) + 1



m = max(count.values())

max_val_wth_key = [key for key in count if count[key] == m]

print(f"Most frequent character: {max_val_wth_key[0]} ({m} times)")

