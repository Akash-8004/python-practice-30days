# 🧠 Day 28 Challenge – Common & Unique Words
# Objective:
# Write a Python program that:
# Takes two sentences as input.

# Outputs:
# Words that appear in both sentences (common words)
# Words that appear in only one of the sentences (unique words)

# 📥 Example Input:
# Enter first sentence: Python is powerful and fast
# Enter second sentence: Python is easy and powerful
# ✅ Expected Output:
# Common words: python, is, powerful, and
# Unique words: fast, easy
# 💡 Hints:
# Use .lower() and .split() to get lowercase word lists.
# Use set() for set operations:
# & for intersection (common)
# ^ for symmetric difference (unique in either but not both)
# Sort the results before printing.


sen1 = input("Enter first sentence: ").lower().split()
sen2 = input("Enter second sentence: ").lower().split()

print(f"Common words: {", ".join(sorted(set(sen1)&set(sen2)))}")
print(f"Unique words: {", ".join(sorted(set(sen1)^set(sen2)))}")
