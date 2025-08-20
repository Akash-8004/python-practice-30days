# ✅ Python Daily Challenge – Day 9
# 🧩 Challenge: Use a Function to Check Prime Numbers in a List
# 🧾 Task:
# Write a function called is_prime(num) that:

# Returns True if the number is prime.

# Returns False otherwise.

# Accept a list of integers from the user (comma-separated).

# Use the function to filter out and print only the prime numbers from that list.

# ✅ Example:
# Input:

# Enter numbers separated by commas: 3, 4, 7, 9, 11, 12
# Output:

# Prime numbers: [3, 7, 11]


# int_ = input("Enter numbers separated by commas: ")
# int_num = int_.split(",")
# num_list = []
# for x in int_num:
#     num_list.append(int(x.strip()))


# def is_prime(num):
#     if num==0 or num==1:
#         return False
#     else:
#         F_counter = 0
#         for i in range(1, num+1):
#             if num%i == 0:
#                  F_counter += 1
    
#         if F_counter>2:
#             return False
#         else:
#             return True


# prime_list = []
# for integers in num_list:
#     if is_prime(integers):
#         prime_list.append(integers)
#     # elif is_prime(integers) == False:
#     #     Not_prime.append(integers)
# print(f"Prime numbers: {sorted(set(prime_list))}")


#--------------------------------------------------------------------------------------------------------------------------------

int_ = input("Enter numbers separated by commas: ")
num_list = [int(x.strip()) for x in int_.split(",")]
print(num_list)


