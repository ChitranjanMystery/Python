# Overloading methods in Python
# Python does not support method overloading like some other languages,
# but we can achieve similar functionality using default arguments.
# Example of method overloading using default arguments
class Area:
    def find_area(self, a = None, b  = None):
        if a!= None and b!= None:
            print("Area of rectangle is", a * b)
        elif a!= None:
            print("Area of square is", a * a)
        else:
            print("Nothing to calculate area")

ob1 = Area()
ob1.find_area()
ob1.find_area(5, 10)
ob1.find_area(5)


# Overriding methods in Python
# Overriding is when a subclass provides a specific implementation of a method
# that is already defined in its superclass.
class Parent:
    def show(self):
        print("Parent class method")

class Child(Parent):
    def show(self):
        print("Child class method")

ob2 = Child()
ob2.show()  # This will call the overridden method in Child class



# Magic methods in Python
# Magic methods (also known as dunder methods) are special methods that start and end with double underscores.
# They allow us to define the behavior of objects for built-in operations.
class Calculator:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

    def __sub__(self, other):
        return self.value - other.value

    def __mul__(self, other):
        return self.value * other.value

    def __truediv__(self, other):
        return self.value / other.value
    
    
ob1 = Calculator(10)
ob2 = Calculator(5)

print(ob1 + ob2)  # Calls __add__
print(ob1 - ob2)  # Calls __sub__
print(ob1 * ob2)  # Calls __mul__
print(ob1 / ob2)  # Calls __truediv__


# Magic methods can also be used for string representation of objects
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person(Name: {self.name}, Age: {self.age})"

    def __repr__(self):
        return f"Person({self.name!r}, {self.age!r})"
ob3 = Person("Alice", 30)
print(ob3)  # Calls __str__
print(repr(ob3))  # Calls __repr__



# Using magic methods for comparison
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        return (self.x, self.y) < (other.x, other.y)

    def __gt__(self, other):
        return (self.x, self.y) > (other.x, other.y)
    def __repr__(self):
        return f"Point({self.x}, {self.y})"
ob4 = Point(1, 2)
ob5 = Point(2, 3)
print(ob4 == ob5)  # Calls __eq__
print(ob4 < ob5)   # Calls __lt__
print(ob4 > ob5)   # Calls __gt__


# Using magic methods for iteration
class MyList:
    def __init__(self, items):
        self.items = items

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.items):
            result = self.items[self.index]
            self.index += 1
            return result
        else:
            raise StopIteration
ob6 = MyList([1, 2, 3, 4])
for item in ob6:
    print(item)  # Calls __iter__ and __next__
