'''Without Arguments Without Return'''

'''
> WAP to extract all the uppercase element from a string
def ex_upper():
    a='HndlKLSKLDJjkckjkj'
    out=''
    for i in a:
        if 'A'<=i<='Z':
            out+=i
    print(out)
ex_upper()

'''

'''
> WAP to extract all the lowercase element from a string
def convert():
    a='python'
    out=''
    for i in range(len(a)):
        if i==0  and 'a'<=a[i]<='z':
            out+=chr(ord(a[i])-32)
        else:
            out+=a[i]

    print(out)
convert()

'''

'''
> WAP to convert first letter of string to uppercase
def convert():
    a='python'
    print(a.capitalize())
convert()
'''

'''
> 
def email():
    a='dhruvkatyal3038@gmail.com'
    sum=0
    for i in a:
        if '0'<=i<='9':
            sum+=int(i)
    print(sum)

email()
'''

'''
>
# def func():
#     a='0101#0110$01'
#     op=''
#     for i in a:
#         if i=='0':
#             op+='1'
#         elif i=='1':
#             op+='0'
#         else:
#             op+='*'
#     print(op)

# func()
'''