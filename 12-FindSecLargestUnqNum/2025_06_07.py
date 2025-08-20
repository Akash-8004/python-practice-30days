#Challenge: Find the Second Largest Unique Number
#Task:

# Ask the user to input a list of integers separated by commas.
# Remove duplicates.
# Find and print the second largest unique number.
# If there's no second largest, print a message like "Not enough unique numbers".

#Example:
# Input:
# Enter numbers separated by commas: 4, 7, 1, 7, 4, 9, 2
# Output:
# Second largest unique number is: 7


integers = input("Enter numbers separated by commas: ")
int_list = [int(x.strip()) for x in integers.split(",")]

new_list = sorted(set(int_list))

if len(new_list)<2:
    print("Not enough unique numbers")

else:
    print(f"Second largest unique number is: {new_list[len(new_list)-2]}")
