# 🧠 Day 26 Challenge – Word Ending Counter
# Objective:
# Write a Python program that:
# Takes a sentence as input.
# Removes punctuation and converts to lowercase.
# Counts how many words end with:

# 'ing'
# 'ed'
# 'ly'

# Displays the count for each.

# 📥 Example Input:
# Enter a sentence: She was running quickly and finished hurriedly.
# ✅ Expected Output:
# Words ending with 'ing': 1
# Words ending with 'ed': 1
# Words ending with 'ly': 2


import string
sen = input("Enter a sentence: ").lower()
for char in string.punctuation:
    sen = sen.replace(char, "")
sen = sen.split()
ingCounter = edCounter = lyCounter =0
for words in sen:
    if words.endswith('ing'):
        ingCounter += 1
    elif words.endswith('ed'):
        edCounter += 1
    elif words.endswith('ly'):
        lyCounter +=1
    # if words[-3:] == 'ing':
    #     ingCounter += 1
    # elif words[-2:] == 'ed':
    #     edCounter += 1
    # elif words[-2:] == 'ly':
    #     lyCounter +=1

print(f"Words ending with 'ing': {ingCounter}")
print(f"Words ending with 'ed': {edCounter}")
print(f"Words ending with 'ly': {lyCounter}")