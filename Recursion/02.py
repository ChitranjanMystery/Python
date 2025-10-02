#Recursion with Looping

'''
> WAP to extract uppercase from string

def cap(a,out='',i=0):
    if i>=len(a):
        return out
    if 'A'<=a[i]<='Z':
        out+=a[i]
    return cap(a,out,i+1)

print(cap(input("enter the string: ")))
'''


'''
>
def integer(a,out=[],i=0):
    if i>=len(a):
        return out
    if type(a[i])==int:
        out+=[a[i]]
    return integer(a,out,i+1)
print(integer([1,2,3,4,5,"hello",9]))
'''


'''
>
def summ(a,out=[],i=0):
    if i>=len(a):
        return out
    if type(a[i])==int:
        sum=0
        for j in str(a[i]):
            sum+=int(j)
        out+=[sum]
    return summ(a,out,i+1)
print(summ([10,'hello',3+5j,321]))
'''

'''
>
def palin(a,rev=[],i=0):
    if i>=len(a):
        return rev
    if type(a[i])==int:
        if str(a[i])==str(a[i])[::-1]:
            rev+=[a[i]]
    return palin(a,rev,i+1)
print(palin([111,12,'hello',3.8,777]))
'''

'''
>
def word_num(l):
    dic={'zero':'0','one':'1','two':'2','three':'3','four':'4','five':'5' ,'six':'6','seven':'7','eight':'8','nine':'9'}
    out=''
    for i in l:
        out+=dic[i]
    return int(out)
print(word_num(['one','seven','zero']))
a=['one','seven','zero']
b=['four','six','nine']
print(word_num(a)+word_num(b))
'''
    
