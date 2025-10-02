# Looping
        # It is control statement where we do same set of instruction again and again until and unless condition becomes false.
        # We use looping to reduce same set of instruction, to avoid redundancy to increase the efficiency.
        # We have two types of loop
            ## While loop
                # It's a looping statement where we same set of instruction again and again until and unless condition becomes false.
                # In While loop we follow some sort of rules:
                # To run a loop we should initialize the starting point.
                # Using while loop we give stop point for the operation.
                # Write the logic in the body of the loop.
                # Update in the form of Increment or decrement the value of the loop.
                
                # Syntax:
                    # Initialization
                    # while condition:
                        # Body of the loop
                        # Increment or decrement
                # Flow Diagram:
                    # Initialization
                    # Condition
                        # True
                            # Body of the loop
                            # Increment or decrement
                            # Condition
                                # True
                                    # Body of the loop
                                    # Increment or decrement
                                    # Condition
                                        # False
                                            # Exit
                                # False
                                    # Exit
                        # False
                            # Exit
            ## For loop




# WAP to print HelloWorld 50 times.
# i = 1
# while i <= 50:
#     print("Hello World")
#     i += 1




# WAP to print 10 natural numbers.
# i = 1   
# while i < 11:
#     print(i, end = " ")
#     i += 1



# WAP to Print all even number till 100.
# i = 2
# while i <= 100:
#     print(i, end = " ")
#     i += 2

# alternate way
# i = 1
# while i%2 == 0 and i <= 100:
#     print(i, end = " ")
#     i += 1



# WAP to print the numbers divisible by 5 and even number between 1 to 50.
# i = 1
# while i <= 50:
#     if i%5 == 0 and i%2 == 0:
#         print(i, end = " ")
#     i += 1


# WAP to reverse a number
# num = 126
# rev = 0
# while num > 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num = num // 10
# print(rev)


## Steps Involved
# print(126 % 10)
# print(126 // 10)
# print(12 % 10)
# print(12 // 10)
# print(1 % 10)
# print(1 // 10)
# print(0 % 10)   # 0
# print(0 // 10)  # 0



# WAP to find the sum of first 10 natural numbers.
# i = 1
# sum = 0
# while i < 11:
#     sum += i
#     i += 1
# print(sum)



# WAP to product first 10 natural numbers.
# i = 1
# prod = 1
# while i < 11:
#     prod *= i
#     i += 1
# print(prod)



# WAP to extract all the uppercase Alphabets from the string.
# s = "Hello World How are you"
# i = 0
# a = ""


'''
>
while i < len(s):
    if 'A' <= s[i] <= 'Z':
        a = a + s[i]
    i += 1 
print(a)
'''


'''
>
while i < len(s):
    if s[i] in 'A-Z':
        a += s[i]
    i += 1
print(a)
'''


# WAP to extract all the integers from the list
# l = [1, 2, 3, 'A', 'B', 'C', 4, 5, 6, 'D', 'E', 'F']
# i = 0
# a = []
# while i < len(l):
#     if type(l[i]) == int:
#         a.append(l[i])
#     i += 1
# print(a)


'''
>
while i < len(l):
    if isinstance(l[i], int):
        a.append(l[i])
    i += 1
print(a)
'''


'''
>
while i < len(l):
    if isinstance(a[i],int):
        a += [l[i]]
    i += 1
print(a)
'''


'''
> WAP to extract all the vowels from the string with their count.
a = "Surprised"
i = 0
v = ""
count = 0
while i < len(a):
    if a[i] in "AEIOUaeiou":
        v += a[i]
        count += 1
    i += 1
print(v)
print("Number of the vowels in the string is: ", count)
'''


'''
> WAP
char = 'DaTAScieNcE'
op = ""
i = 0
while i < len(char):
    if 'A' <= char[i] <= 'Z':
        op = op + char[i]
    i += 1 
print(op + str(len(op)))
'''


'''
> WAP to check whether the string is palindrome or not.
s = "madam"
i = 0
j = len(s) - 1
while i < j:
    if s[i] != s[j]:
        print("Not a palindrome")
        break
    i += 1
    j -= 1
else:   
    print("Palindrome")
'''



'''
>
r = s[::-1]
if s == r:
    print("Palindrome")
else:
    print("Not a palindrome")
'''


## Count Function: It is a inbuilt function which is used to calculate the substring from the given string.
    # Syntax: variable.Count("")


# WAP to convert string into dictionary
# char = "aabbcadabc"
# d = {}
# i = 0
# while i < len(char):
#     d[char[i]] = char.count(char[i])
#     i += 1

# print(d)


'''
> WAP 
a = "collectionc"
d = {}
i = 0
while i < len(a):
    if a.count(a[i]) > 1:
        d[a[i]] = a.count(a[i])
    i = i + 1
print(d)
'''


## Split: It is an inbuilt function which is used to convert a string into a list
    # Syntax: var.split()

'''
>
a = "Hello World"
a = a.split()
print(a)
'''

'''
>
b = "How are you?"
b = b.split()
print(b)
'''


# WAP to extract substring from the string and stores them in a dictionary along the value as reverse of the substring
# a = 'Python is very easy'.split()
# d = {}
# i = 0
# while i < len(a):
#     d[a[i]] = a[i][::-1]
#     i += 1
# print(d)


'''
>
# output = {'python': 'nothpy', 'is': 'is4', 'very': 'yrev', 'easy': 'yaes8'}
a = 'python is very easy'.split()
d = {}
i = 0
while i < len(a):
    if i % 2 == 0:
        d[a[i]] = a[i][::-1]
    else:
        d[a[i]] = a[i] + str(len(a[i] * 2))
    i += 1
print(d)
'''



'''
>
a = 'Something Somewhere is wrong around me always'.split()
d = {}
i = 0
while i < len(a):
    if i % 2 != 0:
        d[a[i]] = a[i][::-1]
    else:
        d[a[i]] = a[i] + str(len(a[i]) * 2)
    i += 1
print(d)
'''





# WAP to take a list and it behaves like a set
# l = [1, 2, 3, 2, 4, 2, 4, 5]
# a = [10, 'hai', 20, 10, 'hai', 3+5j, 'hai']
# s = set()
# out = []
# i = 0
# while  i < len(l):
#     s.add(l[i])
#     i += 1
# print(s)

'''
>
## Alternative
while i < len(a):
    if a[i] not in out:
        out += [a[i]]
    i += 1
print(out)

## alternative
while i < len(a):
    if a[i] not in out:
        if a.count(a[i]) > 1:
            out += [a[i]]
    i += 1
print(out)
'''



# WAP
# a = "aabacdbadc"
# # Output: a4b2c2d2 as string
# d = ""
# i = 0
# while i < len(a):
#     if a[i] not in d:
#         d += a[i] + str(a.count(a[i]))
#     i += 1
# print(d)


'''
>
a = "hello"
b = "bye"

result = ""
i, j = 0, 0

# # Interleave characters using while loop
while i < len(a) or j < len(b):
    if i < len(a):
        result += a[i]
        i += 1
    if j < len(b):
        result += b[j]
        j += 1

print(result)  # Output: "hbeylelo"
'''





# ASCII : American Standard Code for Information Interchange. 
# This are some standards which are followed by the computer where we assign a number to value. 
# 0-9 : 48-57
# a-z : 97-122
# A-Z : 65-90
# It is Categorized as: Char and Ord
    ## Char: It is an inbuilt function which used to get the character with their respective ASCII number.
    ### Eg. char(65)--> 'A'

    ## Order: It is an inbuilt function which used to get the ASCII number with their respective character.
    ### Eg. ord("A")--> 65 

    # Conversion 
    ## (A-Z) --> (a-z)
    ### char(ord('A') + 32)
    ## (a -z) --> (A-Z)
    ## char(ord('a')-32)


'''
> WAP
a = 'haihello'
out = ''
i = 0
while i < len(a):
    if 'a' <= a[i] <= 'z':
        out += chr(ord(a[i]) - 32)
    i = i+1
print(out)
'''



'''
>
a = 'Hai hEllo'
out = "HAI HELLO"
op = ''
i = 0
while i < len(a):
    if 'A' <= a[i] <= 'Z':
        op += a[i]
    elif 'a' <= a[i] <= 'z':
        op += chr(ord(a[i]) - 32)
    else:
        op += chr(32)
    i = i+1
print(op)
'''



'''
> WAP 
a = 'How are you all'
output: 'How_are_you_all
op = ''
i = 0
while i < len(a):
    if 'A' <= a[i] <= 'Z' or 'a' <= a[i] <= 'z':
        op += a[i]
    else:
        op += chr(95)
    i = i+1
print(op)
'''


'''
>
while i < len(a):
    if a[i]=='':
        op += '_'
    else:
        op += a[i]
    i+=1
print(op)
'''



# WAP to check the string is palindrome or not using loop without indexing
# a = 'mom'
# op = ''
# i = 0
# while i < len(a):
#     if a[i] in a:
#         op += a[i][::-1]
#     if a == op:
#         print("It is palindrome")
#     i= i+1


'''
>
Alternative
i = len(a) - 1
while i >= 0:
    op += a[i]
    i-=1
if op == a:
    print("It is a palindrome")
else:
    print("It is not palindrome")
'''



'''
>
a = 'aaabcbc'
# op = 'a3b1c1b2'
op = ''
i = 0
while i < len(a):
    count = 1
    while i + 1 < len(a) and a[i] == a[i + 1]:
        count += 1
        i += 1
    op += a[i] + str(count)
    i += 1
print(op)
'''


'''
>
a = 'aaabcbb'
op = ''
i = 0
count = 1
while i < len(a):
    if i + 1 < len(a) and a[i] == a[i + 1]:
        count += 1
    else:
        op += a[i] + str(count)
        count = 1
    i += 1
print(op)
'''


'''
> alternative
while i < len(a)-1:
    if a[i] == a[i+1]:
        count += 1
    else:
        op += a[i] + str(count)
        count = 1
    i += 1
op = op + a[i] + str(count)
print(op)
'''



# WAP to extract all the integers from a list but the integer must be palindrome
# a = [12,'Hello',121,3+5j,777,999]
# op = []
# i = 0
# while i < len(a):
#     if  isinstance(a[i], int) and str(a[i]) == str(a[i])[::-1]:
#         op.append(a[i])
#         print("Palindrome")
#     else:
#         print("Not palindrome")
#     i+=1
# print(op)



# WAP to remove all the duplicates from the string
# a = 'chitranjan'
# op = ''
# i = 0
# while i < len(a):
#     if a[i] not in op:
#         op += a[i]
#     i += 1
# print(op)


# a = 'Hai Hello'
# op = {'Hai':['Hai',6,'iaH3'],'Hello',['Hello',10,'olleH5']}
# b = a.split(' ')
# op = {}
# i=0
# while i < len(b):
#     op[b[i]] = [b[i],len(b[i])*2,b[i][::-1] + str(len(b[i]))]
#     i += 1
# print(op)




'''
>
a = "(())((())"
op = 1
op = 0
i = 0
while i < len(a):
    if a[i] == '(':
        op+=1
    elif a[i] == ')':
        op-=1
    i+=1
print(op)
'''


# Use count function to do sane question
a = "(())((())"
i = 0
op = 0
print(a.count('(') - a.count(')'))