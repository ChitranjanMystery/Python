# a = "(())((())"
# op = 1
# count = 0
# i = 0
# while i < len(a):
#     if a[i] == "(":
#         count += 1
#     else:
#         count -= 1
#     i += 1
# print(count)


# Abs Function
# The abs() function returns the absolute value of a number.
# Syntax: abs(x)

# Example
# print(abs(a.count('(')-a.count(')')))


# WAP to check whether the numbers is perfect or not
# Perfect number: a number is said to be perfect if the sum of its proper positive divisors is equal to the number itself.
# For example, 6 is a perfect number because 1 + 2 + 3 = 6.

# num = int(input("Enter a number: "))
# sum = 0
# i = 1
# while i < num:
#     if num % i == 0:
#         sum += i
#     i += 1
# print(sum == num)


#Alternative
# while i < int(num/2) + 1:
#     if num % i == 0:
#         sum += i
#     i += 1
# print(sum == num)




# Looping
## For Loop: Same set of instruction is executed multiple times until unless condition is false, but it depends on the collection
# Syntax:
    # for variable in collection:
    #     statements
    #     variable = variable + 1(Increment)
    #     variable = variable - 1(Decrement) 

# range function: It returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at the specified number.
# It is a function where we set limit as per lower, upper and step
# Syntax: range(start, stop, step)

# In for loop we doesn't need to initialize or update to run the loop. It will automatically take as per collection.

# Comparison While or For loop
# In while loop we need to initialize and update to run the loop. It is a controlled loop.
# In for loop we doesn't need to initialize or update to run the loop. It will automatically take as per collection.

# Collection - List, Tuple, String, Set, Dictionary, range
# for i in range(0,10,2):
#     print(i,end='')


# for i in 'python':
#     print(i,end='')



# for i in [1,2,3,4,5]:
#     print(i,end='')



# for i in (1,2,3,4,5):
#     print(i,end='')



# for i in {1,2,3,4,5}:
#     print(i,end='')



# for i in {1:'a',2:'b',3:'c',4:'d',5:'e'}:
#     print(i,end='')


# dict = {1:'a',2:'b',3:'c',4:'d',5:'e'}
# for i in dict:
#     print(dict[i], end='')



# WAP to print early even numbers from 1 to 100
# for i in range(2,101,2):
#     print(i,end=' ')


# WAP to find the length of the collection without using len function
# count = 0
# for i in 'python':
#     count += 1
# print(count)

# for i in [1,2,3,4,5]:
#     count += 1
# print(count)



# WAP to extract all lowercase letter from given string
# word = "Hello World"
# op = ""
# for i in word:
#     if 'a' <= word <= 'z':
#         op+=i
# print(op)


# WAP to extract integers from given list
# for i in [1,'hello',2,5,'handsome']:
#     if isinstance(i, int):
#         print(i)




# WAP to take string and check the number of uppercase and lowercase.
# if the number of uppercase > lowercase then print the same string
# Else print the product of uppercase with length of lowercase


# a = input("Enter the string: ")
# countLow = 0
# countUp = 0
# for i in a:
#     if 'a' <= i <= 'z':
#         countLow+=1
#     else:
#         countUp+=1

# if countUp > countLow:
#     print(a)
# else:
#     print(a + str(countLow * countUp))





# WAP to find the factorial of a number
# num = int(input("Enter the number: "))
# fact = 1
# for i in range(1,num+1):
#     fact *= i
# print(fact)



# WAP to extract all the special characters at even index
# a = input("Enter the string: ")
# op=''
# for i in range(0,len(a),2):
#     if not ('a' <= a[i] <= 'z' or 'A' <= a[i] <= 'Z' or '0' <= a[i] <= '9'):
#         op+=a[i]
# print(op)


## In for loop whenever we are dealing with indexing we use range function. (Mandatory)


# a = [10, 'Hello', 3+5j, [1,2,3], 'Apple']
# # op = [1,5,1,3,5]
# op = []
# for i in range(len(a)):
#     if isinstance(a[i], int) or isinstance(a[i], float) or isinstance(a[i], complex) or isinstance(a[i], bool):
#         op.append(1)
#     else:
#         op.append(len(a[i]))
# print(op)




# a = "python is very easy".split( )
# # op = {'python': 'nothyp5','is',2,'very':'yrev4', 'easy':4}
# op = {}
# for i in range(len(a)):
#     if i%2 == 0:
#         op[a[i]] = a[i][::-1] + str(len(a[i]))
#     else:
#         op[a[i]] = len(a[i])
# print(op)




# WAP to in which we take a list and result in given unique element in the list i.e., remove duplicate values
# a = [1,2,3,4,5,"Hello", 7, 2,3,1,"Hello"]
# op = []
# for i in range(len(a)):
#     if a[i] not in op:
#         op.append(a[i])
# print(op)




# a = 'abcdabc'
# # op = 'a1b2c3d4a1b2c3'
# op = ''
# for i in range(len(a)):
#     if a[i] :
#         op += a[i]+ str(ord(a[i])-96)
# print(op)



