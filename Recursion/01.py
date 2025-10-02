'''
>
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        print(n*fact(n-1))
        return n*fact(n-1)
    
print(fact(5))
'''




'''
>
import sys
sys.setrecursionlimit(1001)

def sum(n):
    if n==1:
        return 1
    
    return n+sum(n-1)
    
print(sum(1000))
'''