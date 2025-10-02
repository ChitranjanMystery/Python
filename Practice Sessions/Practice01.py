# Write a program

'''
>
# input - aaabbccdd
# output - a3b2c2d2
inp = "aaaabbccdd"
op = ""
i = 0
while i < len(inp):
    if inp[i] not in op:
        op += inp[i] + str(inp.count(inp[i]))
    i+=1
print(op)
'''

'''
>
# input --> a = 'python is very easy'
# output = {'python': 'nothpy', 'is': 'is4', 'very': 'yrev', 'easy': 'yaes8'}
a = 'python is very easy'.split()
print(a)
res = {}
i = 0
while i < len(a):
    if i % 2 == 0:
        res[a[i]] = a[i][::-1]
    else:
        res[a[i]] = a[i] + str(len(a[i]* 2))
    i+=1
print(res)
'''


'''
> # Check whether a string is palindrome or not.
inp = input("Enter a string: ")
op = ""
i = 0
j = len(inp) - 1
while i < len(inp):
    if inp[i] != inp[j]:
        print("Not a palindrome")
        break
    i+=1
    j-=1
else:
    print("Palindrome")
'''


'''
> # Omit all capital letters from the string
char = 'DaTAScieNcE'
caps = ""
i = 0
while i < len(char):
    if "A" <= char[i] <= "Z":
        caps += char[i]
    i+=1
print(caps)
'''


'''
>
# WAP to reverse a number
num = int(input("Enter the number: "))
rev = 0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10
print("Number after reverse is: ", rev)
'''



'''
>
# WAP to extract all the vowels from the string with their count.
string = input("Enter a string:")
vowel = ""
cnt = 0
while cnt < len(string):
    if string[cnt] not in vowel and string[cnt] in "AEIOUaeiou":    
        vowel += string[cnt]
    cnt+=1
print("Vowels found are : ", vowel) 
'''



'''
> WAP
# Output: a4b2c2d2 as string
string = "aabacdbadc"
res = ""
i = 0
while i < len(string):
    if string[i] not in res:
        res += string[i] + str(string.count(string[i]))
    i+=1
print("Output: ", res)
'''




'''
>
# Output: "hbeylelo"

a = "hello"
b = "bye"

# 1st way,
# op = "" + a[0] + b[0] + b[1:3][::-1] + a[1:3][::-1] + a[3:]
# print(op)

# 2nd way,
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

print(result)
'''


'''
>
#out = "HAI HELLO"
a = 'Hai hEllo'
op = ""
i = 0
while i < len(a):
    if 'A' <= a[i] <= 'Z':
        op += a[i]
    elif 'a' <= a[i] <= 'z':
        op += chr(ord(a[i]) - 32)
    else:
        op += chr(32) 
    i+=1
print(op)
'''



'''
>
# output: 'How_are_you_all
a = 'How are you all'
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
# op = {'Hai':['Hai',6,'iaH3'],'Hello',['Hello',10,'olleH5']}
a = 'Hai Hello'
b = a.split(' ')
op = {}
i = 0
while i < len(b):
    op[b[i]] = [b[i], len(b[i]) * 2, b[i][::-1] + str(len(b[i]))]
    i += 1
print(op)
'''
