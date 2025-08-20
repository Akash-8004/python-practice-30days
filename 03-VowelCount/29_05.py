# ✅ Problem: Count Vowels in a String
# 🧠 Task:
# Write a Python program that:

# Asks the user to enter a string.

# Counts how many vowels (a, e, i, o, u) are in that string.

# Prints the total number of vowels.


string = input ("Enter a string: ")
commonStr = string.lower()
count = 0
a = 0
e = 0
I = 0
o = 0
u = 0
for i in (commonStr): 
   
    if i in "aeiou":
        if i == "a":
            a+=1
        elif i == "e":
            e+=1
        elif i == "i":
            I+=1
        elif i == "o":
            o+=1
        else: 
            u+=1
        count+= 1
    
print(f"a: {a}\ne: {e}\ni: {I}\no: {o}\nu: {u}")
print(f"Total no: of Vovel: {count}")