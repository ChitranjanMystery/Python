# WAP to print hello world
a= 'Hello, World'
print(a)

# WAP to print a Poem
a = '''Twinkle Twinkle Little Star,
How I wonder what you are,
Up above the world so high,
Like a diamond in the sky'''
print(a)

# WAP to print msg in next line and next tab
a='asjd \naksjdk \tsdfa' #\n- Next Line #\t - Next Tab
print(a)

# WAP to print the sum of two numbers
a=21
b=31
c=a+b
print(c)

# WAP to print a message 
a=input("Enter the msg")
print(a)

# WAP to print sum of two numbers
a=int(input('Enter the first number: '))
b=int(input('Enter the second number: '))
c=a+b
print(c)

# WAP to find the area and parameter of rectangle, square and circle
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=a*b
print("Area of Rectangle: ", c)
d=2*(a+b)
print("Perimeter of Rectangle: ", d)
e=a**2
print("Area of Square: ", e)
f=4*a
print("Perimeter of Square: ", f)
g=3.14*(a**2)
print("Area of Circle: ", g)
h=2*3.14*a
print("Perimeter of Circle: ", h)

# WAP to print last value from a given list
a=[1, 2, 3, 4, 5]
print(a[-1])
#WAP to print reverse of a string
a=input("Enter a String: ")
print(a[::-1])

# WAP to add data to a set
a={1, 2, 3}
a.add('hello')
print(a)

# WAP to take a dictionary to separate keys, values, items
a={'a':100, 'b':200, 'c': 300}
print(a.keys())
print(a.values())
print(a.items())