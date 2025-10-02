# elif Statements

'''
> WAP to check whether the character is uppercase, lowercase, numbers or a special character
a= input("enter the character: ")
if 'A'<=a <='Z':
    print("uppercase")
elif 'a'<=a<='z':
    print("lowercase")
elif '0'<=a<='9':
    print("number")
else:
    print("special character")
'''

'''
> WAP to check a number is single, double, triple or four digit number
num=int(input("enter a number:"))
if num<=9:
    print("single")
elif 10<=num<=99:
    print("double")
elif 99<=num<=999:
    print("triple")
elif 1000<=num<=9999:
    print("four")
'''

'''
> WAP to give a discount price of 2000 if the person is below 18 then he/she will get 30 percent discount if his age is 19-40 20 percent more than 40 50 percent
amount = 2000
age = int(input("enter your age"))
if age<=18:
    dis=(amount- ((30*amount)/100))
    print(dis)
elif 19<=age<=40:
    dis=(amount- ((20*amount)/100))
    print(dis)
else:
    dis=(amount- ((50*amount)/100))
    print(dis)
'''

'''
> WAP to check if the number is divisible by 3 print FIZZ if number is divisible by 5 print BUZZ and by both print FIZZBUZZ
num = int(input("Enter your number: "))
if num%3==0 and num%5==0:
    print("FIZZBUZZ")
elif num%3==0:
    print("FIZZ")
elif num%5==0:
    print("BUZZ")
'''

'''
> WAP to make a structure of report card
a = int(input("enter marks: "))
if a>=90:
    print('A+')
elif 80<=a<=89:
    print('A')
elif 70<=a<=79:
    print('B+')
elif 60<=a<=69:
    print('B')
elif 50<=a<=59:
    print('C+')
elif 40<=a<=49:
    print('C')
elif 33<=a<=39:
    print('D')
else:
    print('E')
'''


'''
> WAP to find greatest among 4 numbers
a1= int(input("enter a number1: "))
a2= int(input("enter a number2: "))
a3= int(input("enter a number3: "))
a4= int(input("enter a number4: "))
'''


'''
>
if a1>a2 and a1>a3 and a1>a4:
    print(a1, 'num1')
elif a2>a1 and a2>a3 and a2>a4:
    print(a2, 'num2')
elif a3>a1 and a3>a2 and a3>a4:
    print(a3, 'num3')
else:
    print(a4, 'num4')
'''

 