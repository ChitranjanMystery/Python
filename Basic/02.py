#input function

'''
>
a=input("enter the message:")
print(a)
print(type(a))
'''

#WAP to print sum of two numbers, numbers should be from user
#a=eval(input("enter the first list"))
#b=int(input("enter the second number"))
#print(type(a))

#WAP to find the area and perimeter of rectangle, square and circle
a=eval(input("enter the length: "))
b=eval(input("enter the breadth: "))

print("areas")
print("area of rectangle")
c= a*b
print(c)

print("Area of square")
d=a**2
print(d)

print("area of circle")
e=3.14*(a**2)
print(e)

print("perimeters")

print("perimeter of rectangle")
f=2*(a+b)
print(f)

print("perimeter of square")
g=4*a
print(g)

print("perimter of circle")
h=2*3.14*a
print(h)

