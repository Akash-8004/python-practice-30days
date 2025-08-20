# 🔥 Day 19 Python Challenge – "Digits Sorted Inside Numbers" 🔢

# 🧪 Challenge: Sort the Digits of Each Number
# You're given a list of numbers separated by commas.
# Your task is to sort the digits inside each number in ascending order, then print all the transformed numbers as a list of integers.

# ✅ Example Input:

# Enter numbers: 4312, 980, 221, 765
# ✅ Expected Output:

# Sorted digit numbers: [1234, 89, 122, 567]
# 💡 Explanation:
# 4312 → 1234
# 980 → 89 (removes the leading 0)
# 221 → 122


num_list = [str(x.strip()) for x in input("Enter numbers: ").split(",")]

sorted_num =[int(''.join(sorted(i))) for i in num_list]

print(sorted(sorted_num))
    

