# 🔢 Day 27 Challenge – Digit Category Counter
# Objective:
# Write a Python program that:

# Takes a string of mixed characters (letters, numbers, symbols).
# Extracts all the digits.
# Counts:
# How many digits are even
# How many are odd
# How many are prime (2, 3, 5, 7)

# 📥 Example Input:
# Enter a string: Order#2023 arrived at 9pm on 5/7/2024!
# ✅ Expected Output:
# Even digits: 4
# Odd digits: 4
# Prime digits: 4
# Digits present: 2, 0, 2, 3, 9, 5, 7, 2, 4
# Even: 2, 0, 2, 2, 4 → 4
# Odd: 3, 9, 5, 7 → 4
# Prime: 2, 2, 3, 5, 7 → 4 unique primes (you can count total or unique — your choice)


string = input("Enter a string: ")
digitSet = []
for letter in string:
    if letter.isdigit():
        digitSet.append(int(letter))
# digitSet = list(digitSet)
print(digitSet)
evenDig = oddDig = primeDig = 0

def is_prime(num):
    if num in (2, 3, 5, 7):
        return True
    return False


even = []
odd = []
prime = []
for digit in digitSet:
    if is_prime(digit):
        prime.append(digit)
        primeDig += 1
    if digit%2 == 0:
        even.append(digit)
        evenDig +=1
    elif digit%2 != 0:
        odd.append(digit)
        oddDig +=1

print(f"Even digits: {evenDig}")
print(f"Odd digits: {oddDig}")
print(f"Prime digits: {primeDig}")
print(f"Digits present: {",".join(map(str,digitSet))}")
print(f"Even: {",".join(map(str,even))}")
print(f"Odd: {",".join(map(str,odd))}")
print(f"Prime: {",".join(map(str,prime))}")


