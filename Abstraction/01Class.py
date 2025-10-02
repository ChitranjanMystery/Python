'''
# a = "Hai"
# b = "a"
# op = "Hi"
>
class A(str):
    def __init__(self, a):
        self.a = a 
    
    def __sub__(self, other):
        out = ''
        for i in self.a:
            if i not in other.a:
                out += i
        return out

ob1 = A("Hai")
ob2 = A("a")
print(ob1-ob2)

'''




class Mul(str):
    def __init__(self, a):
        self.a = a 
    
    def __add__(self, other):
        return self.a + other.a

ob1 = Mul('Hai')
ob2 = Mul('a')
print(ob1  + ob2)