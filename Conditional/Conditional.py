# WAP if the company is giving > 4 lakh then please do register
sal=int(input("Enter the salary: "))
if sal>=400000:
    print("Please do register")

# WAP to check the number is even
num=int(input("Enter a number: "))
if num%2==0:
    print("The number is even")

# WAP to check if the data is integer
num=eval(input("Enter a number: "))
if type(num)==int:
    print("The data is integer")

# #WAP to print last value from list but it should be string and length>3
lst=[1, 2, 3, "hello"]
last=lst[-1]
if (len(last)>3 and type(last)==str):
    print('Yes', last)

# WAP to check the char is uppercase
char=input("Enter a char: ")
if 'A'<=char<='Z':
#if 'z'<=char<='z':
#if '0'<=char<='9':
    print("Uppercase")

print(isinstance(31,int))

# WAP to check the data is a multi valued datatype
data=eval(input("Enter a data: "))
if type(data) in [str, tuple, list, set, dict]:
    print("Multivalued", type(data))

# #WAP to check the number is even or odd
num=int(input("Enter a number: "))
if num%2==0:
    print("Even")
else:
    print("Odd")

# WAP to check if the char is vowel or consonant
char=input("Enter a char: ")
if char in ['a', 'e', 'i', 'o', 'u']:
# if char in 'AEIOUaeiou':
    print("Vowel")
else:
    print("Consonant")

# WAP if the number is even or not, if the number is even, print cube of it
num=int(input("Enter a number: "))
if num%2==0:
    print("Even", num**3)
else:
    print("Odd", num**2)

a=[1, "HELLO"]
if type(a[0]) == type(a[1]):
    print("Homogenous")
else:
    print("Heterogenous")

# WAP to check if the char is uppercase, lowercase, number, special char
char=input("Enter the data: ")
if 'A'<= char <='Z':
    print("Uppercase")
elif 'a'<= char <='z':
    print("lowercase")
elif '0'<= char <='9':
    print("Number")
else:
    print("special char")

num=int(input("Enter a number: "))
if 0 <= num <=9:
    print("One digit")
elif 10 <= num <= 99:
    print("Two digits")
elif 100 <= num <= 999:
    print("Three digits")
elif 1000 <= num <= 9999:
    print("Four digits")
else:
    print("More than four digits")

# WAP to give a discount amount of 2000 if the person is below 18, 30% discount, if between 19-40 - 20% discount, if more than 40 - 50% discount 
age = int(input("Enter your age: "))
price=2000
if age<18:
    price-=(price*0.3)
    print(price)
elif 19<age<40:
    price-=(price*0.2)
    print(price)
else:
    price-=(price*0.5)
    print(price)


# WAP to check if the number is divisible by 3, print FIZZ or if num/5=BUZZ or num/(3 and 5)=FIZZ BUZZ
num=int(input("Enter a number: "))
if (num%3 and num%5)==0:
    print("FIZZ BUZZ")
elif num%3==0:
    print("FIZZ")
elif num%5==0:
    print("BUZZ")
else:
    print("Not divisible")

marks=int(input("Enter a number: "))
if 0 <= marks <= 100:
    if marks >= 90:
        grade = 'A'
    elif marks >= 80:
        grade = 'B'
    elif marks >= 70:
        grade = 'C'
    elif marks >= 60:
        grade = 'D'
    elif marks >= 50:
        grade = 'E'
    else:
        grade = 'F'
    print("Grade:", grade)
else:
    print("Invalid marks. Please enter a value between 0 and 100.")


num1, num2, num3, num4 = eval(input("Enter the four numbers: "))
if num1>num2 and num1>num3 and num1>num4:
    print("First is greatest")
elif num2>num3 and num2>num4:
    print("second is greatest")
elif num3>num4:
    print("third is greatest")
else:
    print("fourth is greatest")

# WAP to check if the number is divisible by 5 and even number
num=int(input("Enter a number: "))
if num%5==0:
    if num%2==0:
        print(num, "is Divisible by 5 and even number.")
    else:
        print("Divisible by 5 but Odd number")
else:
    print("Not divisible by 5")

# WAP to check if the data is single valued or multi valued data, if multi valued data lenght should be greater than 4
data=eval(input("Enter the data: "))
if isinstance(data, (list, tuple, set)):
    if len(data) > 1:
        if len(data) > 4:
            print("Multi-valued data with length greater than 4")
        else:
            print("Multi-valued data but length is 4 or less")
    else:
        print("Single-valued data")
else:
    print("Single-valued data")

# WAP to check if the char is vowel or consonant but using nestedif
char=input("Enter a char: ")
if 'A'<=char<='Z' or 'a'<=char<='z':
    if char in 'AEIOUaeiou':
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Not an alphabet")

a, b, c = eval(input("Enter the four numbers: "))
if a>b:
    if a>c:
        print("a is the greatest")
    else:
        print("c is the greatest")
else:
    if b>c:
        print("b is the greatest")
    else:
        print("c is the greatest")

a=input("Enter userid: ")
b=input("Enter userpass: ")
userid="shivam"
userpass="password"

if userid==a:
    if userpass==b:
        print("Logged in")
    else:
        print("Wrong Pass")
else:
    print("Wrong userid")