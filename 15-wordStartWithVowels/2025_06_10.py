# 🧠 Challenge: Count Words That Start with a Vowel
# 🔧 Task:
# Ask the user to enter a input("Enter a sentence: ").lower().split()tence.

# Count how many words in the input("Enter a sentence: ").lower().split()tence start with a vowel (a, e, i, o, u).

# Ignore case (e.g., "Apple" and "apple" both count).

# Print the total number of such words.




print(f"Words starting with vowels: {len([word.strip('.,!?') for word in input('Enter a sentence: ').lower().split() if word.strip('.,!?').startswith(('a','e','i','o','u'))])}")
