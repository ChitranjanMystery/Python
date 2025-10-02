'''
# conditional statements
    > The conditional statement is used to check the condition and execute the code based on the condition.
    > there are 3 types of conditional statements
        1. if
        2. if else
        3. if elif else
        4. nested if
    > if statement is used to check the condition and execute the code if the condition is true.
    > if else statement is used to check the condition and execute the code if the condition is true or false.
    > if elif else statement is used to check the condition and execute the code if the condition is true or false.
    > nested if statement is used to check the condition and execute the code if the condition is true or false.
'''

'''
> WAP to check if the company is giving more than 4 lakhs or 4 lakhs then please do register
sal= int(input("enter the salary:"))
if sal>=400000:
    print("plz do register....")
'''

'''
>WAP to check the number is even
num=int(input("enter the number: "))
if num%2==0:
    print("even")
'''


'''
> WAP to check the data is integer
data= eval(input("enter the data:"))
if type(data)==int:
    print("integer")
'''

'''
> WAP tp print last value from a list but it should be string and len should be more than 3
data=eval(input("enter the list:"))
if type(data[-1])==str and len(data[-1])>3:
    print("ok",data[-1])
'''

'''
> WAP to check the character is uppercase
c=input("enter the char:")
if 'A'<=c<='Z':
    print("yes")

print(isinstance(2.3,float))
'''

'''
WAP to check the data is multivalue
data= eval(input("enter the data"))
if type(data) in [str,list,set,dict,tuple]:
    print("yes")
'''

'''
>
WAP to check the number is even or odd
a=int(input("enter the number: "))
if a%2==0:
    print("even")
else:
    print("odd")
'''

'''
> WAP to check the char is vowel or a consonant
a=input("enter the char: ")
if a in ['a','e','i','o','u','A','E','O','I','U']:
    print("vowel")
else:
    print("consonant")
'''

'''
> WAP to check the number is even or odd if the num is even print cube of it otherwise print square of it
# a=int(input("enter the num: "))
# if a%2==0:
#     print(a**3)
# else:
#     print(a**2)
'''

'''
>
a= eval(input("enter: "))
if type(a[0])==type(a[1]):
    print("homo")
else:
    print("heterogeneous")
'''
