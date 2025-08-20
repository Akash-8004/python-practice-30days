# 🧠 Challenge: Count Word Frequency in a Sentence
# 🔧 Task:
# Ask the user to input a sentence.

# Convert the sentence to lowercase and ignore punctuation (you can just remove periods, commas, etc.).

# Count how many times each word appears.

# Print the word counts clearly.

# ✅ Example:
# Input:

# Enter a sentence: The sun shines, and the sun sets.
# Output:

# Word frequency:
# the: 2  
# sun: 2  
# shines: 1  
# and: 1  
# sets: 1
from collections import Counter
sen = sorted(input("Enter a sentence: ").replace(",", "").replace(".", "").lower().split())

count = Counter(sen)
for key in count:
    print(f"{key}: {count[key]}")

