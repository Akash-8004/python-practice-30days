# 🚀 Day 21 Python Challenge – “Find the Most Common Digit Across Numbers” 🔢
# 🧪 Challenge:
# You're given a list of positive integers separated by commas.
# Your task is to find the digit (0–9) that appears most frequently across all the numbers.

# ✅ Example Input:
# Enter numbers: 123, 456, 789, 123
# ✅ Expected Output:
# Most frequent digit(s): 1, 2, 3 (2 times)
# 💡 Instructions:
# Treat all numbers as digit sequences.
# Count frequency of each digit across all numbers.
# If there's a tie, print all tied digits.
from collections import Counter
num_list = [str(x.strip()) for x in input("Enter numbers: ").split(",")]
seperate_num = [i for x in num_list for i in x]

count_dict = Counter(seperate_num)
max_value = max(count_dict.values())
max_value_key = [key for key, value in count_dict.items() if value == max_value]
print(f"Most frequent digit(s): {', '.join(max_value_key)} ({max_value} times)")