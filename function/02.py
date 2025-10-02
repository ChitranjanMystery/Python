'''With Arguments Without Return'''

'''
>
def sum(a,b):
    print(a+b)

sum(3,6)
sum(int(input("enter a: ")), int(input("enter b: ")))
'''

'''
>
def extract(a):
    op=''
    for i in range(len(a)):
        if i%2!=0:
            if 'A'<=a[i]<='Z':
                if ord(a[i])%3==0:
                    op+=a[i]
    print(op)

extract(input("enter the string: "))
'''

'''
>
def palindrome(a):
    rev=[]
    for i in a:
        if type(i)==int and str(i)==str(i)[::-1]:
            rev+=[i]
    print(rev)

palindrome([12,121,111,1,'hello',965])
'''
