# 🧠 Challenge: Character Type Count
# Task:
# Write a Python program that takes a sentence as input and counts the number of:

# Alphabets (a–z, A–Z)

# Digits (0–9)
# Spaces

# Special characters (anything else)

# 💡 Example:
# Input:
# Hello World! Python 3.9 is awesome :)

# Output:

# yaml
# Copy
# Edit
# Alphabets: 25  
# Digits: 2  
# Spaces: 6 
# Special characters: 4
def charCount(sen):
    alphaCount = digitCount = spacesCount = specialCount = 0
    for char in sen:
        if char.isdigit():
            digitCount += 1
        elif not char.isalnum() and not char.isspace():
            specialCount += 1
        elif char.isspace():
            spacesCount += 1
        else:
            alphaCount += 1

    return alphaCount, digitCount, spacesCount, specialCount
    
a, d, s, sp = charCount(input("Input: "))

print(f"Alphabets: {a}")
print(f"Digits: {d}")
print(f"Spaces: {s}")
print(f"Special characters: {sp}")
