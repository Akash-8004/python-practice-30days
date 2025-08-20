# 🔍 Day 25 Challenge: Longest Word Finder
# Task:
# Write a Python program that takes a sentence as input and returns:

# The longest word(s) in the sentence

# Their length

# How many times each longest word appears

# ✅ Example Input:
# Enter a sentence: Python is an amazing programming language

# ✅ Expected Output:
# Longest word(s): programming, language (11 characters)
# 'programming' appears 1 time
# 'language' appears 1 time


from collections import Counter
sen = input("Enter sentence: ").split()

word_len = {word: len(word) for word in sen}

longest_len = max(word_len.values())

longest_word = [word for word, len in word_len.items() if len == longest_len]

count = Counter(sen)

print(f"Longest word(s): {",".join(longest_word)} ({longest_len} characters)")
for word in longest_word:
    print(f"'{word}' appears {count[word]} time(s)")