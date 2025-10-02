'''
> WAP to check the number is divisble by 5 and even number
a= int(input("enter a number: "))
if a%5==0:
    if a%2==0:
        print("ok")
    else:
        print("not by 2")
else:
    print("none")
'''


'''
> WAP to check the data is a mvdt or svdt if it is a mvdt it len should be more than 4 
a= eval(input("enter value: "))
if type(a) in [str,list,dict,set,tuple]:
    if len(a)>=4:
        print("multivalued and len is greater than 4\n", len(a))
    else:
        print("multivalued datatype and len is not more than 4\n", len(a))
else:
    print("single valued datatype")
'''



'''
> WAP to check whether the char is vowel or a consonant
c = input("enter character: ")
if 'A'<=c<='Z' or 'a'<=c<='z':
    if c in "AEIOUaeiou":
        print("vowel")
    else:
        print("consonant")
else:
    print("not a alphabet")
'''



'''
> WAP to  greatest among 3 numbers using nested if
a,b,c = eval(input("enter a num: "))
if a>b:
    if a>c:
        print("a is greater")
    else: 
        print("c is greater")
else:
    if b>c:
        print("b is greater")
    else:
        print("c is greater")
'''



'''
> WAP to create login credential
username = "dhruv1234"
lpassword = "@5634"
uid = input("enter user id: ")
if uid==username:
    password = input("enter password: ")
    if password==lpassword:
        print("success")
    else:
        print("enter correct password")
else:
    print("enter valid id")
'''