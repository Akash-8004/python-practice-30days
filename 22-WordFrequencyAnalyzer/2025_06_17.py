# 🧠 Challenge: Word Frequency Analyzer (Case-Insensitive)
# 🔹 Task:
# Write a program that takes a sentence as input and prints the frequency of each unique word in descending order of frequency.

# ✍️ Example:
# Input:
# "Python is great and Python is easy to learn"

# Output:
# python: 2
# is: 2
# great: 1
# and: 1
# easy: 1
# to: 1
# learn: 1
# ✅ Convert everything to lowercase.
# ✅ Ignore punctuation like , . ! ?
# ✅ Use Counter from collections or your own dictionary logic.


from collections import Counter
sen = input("enter a sentence: ").lower().split(" ")
print(sen)
count = Counter(sen)
for key in count:
    print(f"{key}: {count[key]}")