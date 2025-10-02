'''With Argument With Return'''

'''
>
def upp(a):
    out=''
    for i in a:
        if 'a'<=i<='z':
            out+=chr(ord(i)-32)
        else:
            out+=i
    return out
print(upp('NEElima'))
'''

'''
>
def great(a):
    bigg=a[0]
    for i in a:
        if type(i)==int:
            if i>bigg:
                bigg=i
    return bigg
print((great([-2,-3,-4,-5,-6,-100,-1])))
'''

'''
>
def func(a):
    op=[]
    for i in range(len(a)):
        if type(a[i])==str and i%2==0:
            op+= [len(a[i])*2]
        else:
            op+=[a[i]]
    return op
print(func([10,'hello','star',8,3+5j,'ab',9,4.5,'happy']))
'''



