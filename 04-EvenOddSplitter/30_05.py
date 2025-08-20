# ✅ Problem: Even and Odd Splitter
# 🧠 Task:
# Write a program that:

# Asks the user to enter a list of integers, separated by commas (like: 5,12,7,8,3).

# Converts the input into a list of integers.

# Splits the list into two new lists:

# One with even numbers

# One with odd numbers

# Prints both lists separately.


user_input = input("Enter intergers seperated by commas: ")
user_input_into_list = user_input.split(",")
# user_input_into_list.sort()

# print(user_input_into_list)

even_list = []
odd_list  = []

for x in user_input_into_list:
        
        i = int(x)
        if i%2 == 0:
         even_list.append(i)
        else:         
         odd_list.append(i)

even_list.sort()
odd_list.sort()

print(f"Even int list: {even_list}")
print(f"Odd int list: {odd_list}")
    
    










#     if x/2 == 0:
#         even_list.append(x)
#     else:
#         odd_list.append(x)

# print(f"Even int list: {even_list}")
# print(f"Odd int list: {odd_list}")