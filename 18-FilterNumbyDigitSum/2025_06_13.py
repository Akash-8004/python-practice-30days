# 🚀 Day 20 Python Challenge – "Digit Sum Filter" 🔢

# 🧪 Challenge: Filter Numbers by Digit Sum
# You're given a list of integers separated by commas.
# Your task is to filter and print only those numbers whose digits sum up to an even number.

# ✅ Example Input:

# Enter numbers: 123, 45, 88, 19, 100
# ✅ Expected Output:

# Numbers with even digit sum: [123, 88, 100]
# 💡 Explanation:
# 123 → 1+2+3 = 6 ✅
# 45 → 4+5 = 9 ❌
# 88 → 8+8 = 16 ✅
# 19 → 1+9 = 10 ✅


num_list = [str(x.strip()) for x in input("Enter numbers: ").split(",")]

even_list = [int(i) for i in num_list if sum([int(x) for x in i])%2 == 0]
        
print(even_list)

# for i in num_list:
#     sorted_i = sorted(i)
#     sorted_i_int = [int(x) for x in sorted_i]
    
#     total = sum(sorted_i_int)
#     if total%2 == 0:
#         even_list.append(int(i))
    


        