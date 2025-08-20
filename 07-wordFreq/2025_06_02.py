# 🧩 Challenge: Count Words and Their Frequency
# 🧾 Task:
# Write a Python program that:

# Accepts a sentence (string) from the user.

# Converts it to lowercase.

# Splits the sentence into words.

# Counts how many times each word appears.

# Prints each word along with its frequency, in descending order of frequency.

# ✅ Example:
# Input:
# Enter a sentence: This is a test. This test is only a test.
# Output:
# Word frequencies:
# test: 3
# this: 2
# is: 2
# a: 2
# only: 1

# sen = input("Enter sentence: ")
# sen_lowerC = sen.lower().replace(".", "")

# # print(sen_lowerC.split(" "))
# words = sen_lowerC.split(" ")

# eachWord = {}
# for word in words:
#     if word in eachWord:
#         eachWord[word] += 1
#     else:
#         eachWord[word] = 1

# print(eachWord)



from collections import Counter
sen = input("Enter sen: ").lower().replace(".", "")
sen_pure = sen.split(" ")
count = Counter(sen_pure)
print(count)