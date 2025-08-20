# 🔹 Day 22 Challenge: Group Words by Their Length
# Problem:

# Write a Python program that takes a sentence as input and returns a dictionary where the keys are word lengths and the values are lists of words of that length.

# Example Input:
# kotlin
# Enter a sentence: Python is an amazing language for data science

# Expected Output:
# python
# {
#   6: ['Python'],
#   2: ['is', 'an'],
#   7: ['amazing'],
#   8: ['language'],
#   3: ['for'],
#   4: ['data'],
#   7: ['science']
# }


# import pprint
# sen = input("Enter a sentence: ")
# wordlist = [words for words in sen.split(" ")]
# dict ={}
# for word in wordlist:
#     dict.update({len(word): [words for words in wordlist if len(words) == len(word)]})

# pprint.pprint(dict)


import pprint

sen = input("Enter a sentence: ")
wordlist = sen.split()  # No need for list comprehension here

length_dict = {}

for word in wordlist:
    word_len = len(word)
    
    if word_len not in length_dict:
        # First time this length is seen, so collect all words of this length
        length_dict[word_len] = [w for w in wordlist if len(w) == word_len]

pprint.pprint(length_dict)
