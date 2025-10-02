'''
# Local and Global Variables
    # Global Variables
        # Global variables are declared outside of functions and can be accessed from anywhere in the code.
        # This are the variables which are created inside the main space.
        # It is possible to access, modify global variables inside the main function. 
        # It is possible to access global variables inside the method area but we cannot modify inside the function.
        # To modify the global variable inside the function, we need to use the keyword 'global' before the variable name.

    # Local Variable
        # This are variables which are created inside the method space.
        # It is possible to access, modify local variables inside the same function.
        # It is possible to access local variables inside the nested function but we cannot modify directly inside the nested function.
        # We have 'local' keyword to modify the local variable inside the nested function.
        # To modify the local variable inside the nested function, we need to use the keyword 'nonlocal' before the variable name.
'''

'''
> Without using global keyword
a, b = 10, 20
def add():
    print("Inside the function")
    print("a :", a)
    print("b :", b)
    print("a + b = ", a + b)  # Accessing global variables
print("Outside the function")
print(a+b)
b = 30  # Modifying global variable b
add()  # Calling the function to see the output
'''


'''
> Using global keyword

a = 10
b = 20
def add():
    global a, b  # Declare a and b as global variables
    print("Inside the function")
    print("a :", a)
    print("b :", b)
    print("a + b = ", a + b)  # Accessing global variables
print("Outside the function")
print(a+b)
a = 15  # Modifying global variable a
print(a)
add()  # Calling the function to see the output
print(a)
'''



# using local variable
'''
> In this code, we have defined a function `road` that contains local variables `x` and `y`.
m, n = 10, 20
def road():
    x,y = 30, 40
    print("Inside the function")
    print("x :", x)
    print("y :", y)
    print("x+y = ", x + y)  # Accessing local variables
    def inner():
        print("Inside the inner function")
        print("x :", x)
        print("y :", y)
        print("x+y = ", x + y)
    print(x+y)
    inner()  # Calling the inner function to see the output
print("Outside the function")
print("m :", m)
print("n :", n)
road()  # Calling the function to see the output
'''



# using nonlocal variable
'''
> In this code, we have defined a function `local` that contains local variables `p` and `q`. The inner function `inner` modifies the value of `q` using the `nonlocal` keyword.

m, n = 100, 200
def local():
    p, q = 10, 20
    print("Inside the function")
    print("p :", p)
    print("q :", q)
    print("p+q = ", p + q)  # Accessing local variables
    def inner():
        nonlocal q  # Declare q as nonlocal variable
        q = 50
        print("Inside the inner function")
        print("p :", p)
        print("q :", q)
    print(p, q)
    inner()  # Calling the inner function to see the output
    print(p, q)
print("Outside the function")
print("m :", m)
print("n :", n)
local()  # Calling the function to see the output
'''