# 🧠 Day 29 Challenge – First Letter Word Grouping
# Objective:
# Write a Python program that:
# Takes a sentence as input.
# Groups words based on their first letter (case-insensitive).
# Displays a dictionary where:
# Keys are first letters
# Values are lists of words that start with that letter

# 📥 Example Input:
# Enter a sentence: Data drives decisions and discovery daily
# ✅ Expected Output:
# {
#   'd': ['Data', 'drives', 'decisions', 'discovery', 'daily'],
#   'a': ['and']
# }

sen = input("Enter a sentence: ")
senLower = sen.split()
groupWord = {}
for word in senLower:
    first_lett = word[0].lower()
    if first_lett in groupWord:
        groupWord[first_lett].append(word)
    else:
        groupWord[first_lett] = [word]
    
for key in sorted(groupWord):
    print(f"{key}: {groupWord[key]}")