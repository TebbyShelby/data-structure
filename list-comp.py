#list comprehension

# use a different loop variable name to avoid shadowing
# x = [i for i in range(10) if i + 3 == 4]
# print(x)

# x = []
# for i in range(10):
#     x.append(i)

# print(x)

####-----------------------#####


# Question 1 — squares of odd numbers
# Task: Given nums = list(range(1, 11)), 
# make a list of squares of the odd numbers using a single list comprehension.

# nums = [i**2 for i in range(11) if i % 2 != 0]
# print(nums)


# Question 2 — flatten and transform a matrix
# Task: Given matrix = [[1,2,3],[4,5,6],[7,8,9]], 
# produce a single flat list where each odd element is 
# decremented by 1 and each even element is left as-is, 
# using a single (possibly nested) list comprehension.

matrix = [[1,2,3],[4,5,6],[7,8,9]]
list = [num-1 if num % 2 != 0 else num for row in matrix for num in row]
print(list)


