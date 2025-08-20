# ✅ Day 24 Challenge – Word Frequency with Threshold
# Write a Python program that:

# Takes a sentence as input.

# Converts it to lowercase and removes punctuation.

# Splits it into words.

# Counts the frequency of each word.

# Only prints words that appear more than once, sorted by frequency (descending).

# 🔧 Sample Input:
# Enter a sentence: Data science is fun. Data is powerful. Fun is good!
# ✅ Expected Output:
# is: 3
# data: 2
# fun: 2


from collections import Counter
import string
sen = input("Enter a sentence: ").lower()
for char in string.punctuation:
    sen = sen.replace(char, "")
sen = sen.split(" ")
count = Counter(sen)
for key, value in sorted(count.items(), key = lambda x: x[1], reverse=True):
    if value > 1:
        print(f"{key}: {count[key]}")