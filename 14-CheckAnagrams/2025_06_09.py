# 🧠 Challenge: Check if Two Strings Are Anagrams
# 🔧 Task:
# Ask the user to enter two strings.
# Clean the strings: remove spaces and convert to lowercase.
# Check if they are anagrams (contain the same letters in a different order).
# Print whether they are anagrams or not.

# 📝 What is an Anagram?
# Two words are anagrams if they contain the same characters (with the same frequency), but in a different order.

# Examples:
# "listen" and "silent" → ✅ Anagram
# "hello" and "world" → ❌ Not anagram
# "Dormitory" and "Dirty room" → ✅ Anagram (ignore spaces and case)

from collections import Counter
F_word = input("Enter First word: ").lower().replace(" ", "")
S_word = input("Enter Second word: ").lower().replace(" ", "")

F_sorted = Counter(F_word)
S_sorted = Counter(S_word)

print(F_sorted)
print(S_sorted)
if F_sorted == S_sorted:
    print("yyy")
else :
    print("nnnn")



# def Check_anagram(str1, str2):
#     if str1 == str2:
#         return True
#     else:
#         return False

# if Check_anagram(F_sorted, S_sorted):
#     print("Anagram")
# else:
#     print("Not Anagram")

# from itertools import zip_longest

# names = ['Alice', 'Bob']
# scores = [85, 90, 78]

# for name, score in zip_longest(names, scores, fillvalue='N/A'):
#     print(f"{name} scored {score}")
