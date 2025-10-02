'''
> Abstraction is a concept in object-oriented programming that allows you to hide the complex implementation details and show only the essential features of an object. 
It helps in reducing programming complexity and effort.
# Example of Abstraction in Python using Abstract Base Classes (ABC)

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):+
        pass

    @abstractmethod
    def perimeter(self):
        pass
'''

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

ob1 = Rectangle(5, 10)
print("Area of rectangle:", ob1.area())
print("Perimeter of rectangle:", ob1.perimeter())



class message(ABC):
    @abstractmethod
    def getName(self):
        pass

    @abstractmethod
    def greet(self):
        pass

class Details(message):
    
    def __init__(self, name):
        self.name = name

    def getName(self):
        return f"Your Name is {self.name}"

    def greet(self):
        return f"Good Morning, {self.name}"

p1 = Details("Ravi")
print("Your Name is :", p1.getName())
print("Message to be delivered: ", p1.greet())
