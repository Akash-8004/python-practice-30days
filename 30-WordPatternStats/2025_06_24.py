# 🧠 Day 30 Challenge – Word Pattern Stats
# Objective:
# Write a program that:
# Takes a sentence as input.
# Cleans punctuation and converts to lowercase.
# Finds and prints:
# Total number of unique words
# The most frequent word(s)
# All words grouped by their length (like {2: ['is', 'an'], 5: ['apple', 'grape']})

# 📥 Example Input:
# Enter a sentence: This is a test. This test is only a test!
# ✅ Expected Output:
# Unique words: 5
# Most frequent word(s): test (3 times)
# Words grouped by length:
# {4: ['this', 'test', 'this', 'test', 'test'], 2: ['is'], 1: ['a'], 4: ['only']}


from collections import Counter
import string
sen = input("Enter a sentence: ").lower()
for char in string.punctuation:
    sen = sen.replace(char, "")
sen = sen.split()

unique_word = set(sen)
print(f"Unique words: {len(unique_word)}")

frequeancy = Counter(sen)
for key, value in frequeancy.items():
    if frequeancy[key] == max(frequeancy.values()):
        print(f"Most frequent word(s): {key} ({frequeancy[key]} times)")

grouped_word = {}
for word in sen:
    word_len = len(word)
    if word_len in grouped_word:
        grouped_word[word_len].append(word)
    else:
        grouped_word[word_len] = [word]
print(grouped_word)