# 🧠 Challenge: Find the Most Common Digit in a Number
# 🔧 Task:
# Ask the user to enter a positive integer number.

# Count how many times each digit (0–9) appears in the number.

# Print the digit that occurs the most along with how many times it appears.

# ✅ Example:
# Input:


# Enter a number: 771452327
# Output:

# Most frequent digit: 7 (3 times)

from collections import Counter
num = (input("Enter a number: "))
Count = Counter(num)

max_freq = max(Count.values())

key = [int(val_key) for val_key, val in Count.items() if val == max_freq]

if len(key)>1:
    print(f"Most frequent digit: {key[0],key[1]} ({max_freq} times)")
else:
    print(f"Most frequent digit: {key[0]} ({max_freq} times)")

