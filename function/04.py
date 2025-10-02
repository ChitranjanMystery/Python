'''Wihtout Arguments With Return'''

'''
>
def RRR():
    return 1,2,3
a,b,c=RRR()
print(RRR())
'''

'''
>
def upp():
    a='ISJKkjdc'
    out=''
    for i in a:
        if 'A'<=i<='Z':
            out+=i
    return out
print(upp())
'''

'''
>
def ex_up():
    a='AAABBBBCCCDDDEEE'
    count=0
    for i in range(len(a)):
        if 'A'<=a[i]<='Z' and i%2==0 and ord(a[i])%3==0:
            count+=1
    return count

print(ex_up())
'''

'''
>
def pyhton():
    a='Pyhton is Programming Language'.split()
    op={}
    for i in a:
        if i[0] not in op:
            op[i[0]]=[i]
        else:
            op[i[0]].append(i)
    return op

print(pyhton())
'''


'''
>
def repeat():
    a=['hai',10,10,'hai',3+4j,10,'hai',[1,2,3]]
    op=[]
    for i in a:
        if a.count(i)>1 and i not in op:
            op+=[i]
    return op
print(repeat())
'''

