'''
Note: Python is a dynamic in nature.
# Multiple inheritance
    > It's a type of inheritance where we deviated properties from multiple parents to a single child class.
    Diagram:
        | Parent Class1 |     | Parent Class2 |     | Parent Class3 |
                |___________________|______________________|
                                    |
                            | Child Class |

    Syntax:
        Class A:
            // Block of statement
        Class B:
            // Block of statement
        Class C:
            // Block of statement
        Class D(A, B, C):
            // Block of statement      
'''



'''
>
class A:
    a = 10

class B:
    v = 90
    f = 45

class C:
    a = 300

class D(C, B, A):
    p = 400

print(A.a)
print(B.f, B.v)
print(C.a)
print(D.a)
'''


'''
>
class Bat:
    size = "3 Feet"
    brand = "Kashmiri Willow"
    merchandise = "MRF"
    def __init__(self, size, brand, merchandise):
        self.size = size
        self.brand = brand
        self.merchandise = merchandise

class Ball:
    material = "leather"
    color = "Pink"
    merchandise = "Cosco"

class Pitch:
    length = "22 Yard"
    type_of_ground = "Dry and grassy"
    loc = "Ahmadabad"

class Cricket(Bat, Ball, Pitch):
    League = "Test Match"

print(f"Details of Bat are : {Bat.size}, {Bat.brand},{Bat.merchandise}")
print(f"Details of Ball are: {Ball.color}, {Ball.material}, {Ball.merchandise}")
print(f"Details of Pitch: {Pitch.length}, {Pitch.type_of_ground}, {Pitch.loc}")
print(f"Details: {Cricket.merchandise}")
'''



'''
>
class UpperCase:
    Upper_char = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    def __init__(self, Upper_char):
        self.Upper_char = Upper_char

class LowerCase:
    Low_char = 'abcdefghijklmnopqrstuvwxyz'

class Number:
    num = '0123456789'

class Character(UpperCase, LowerCase, Number):
    special_symbol = '!@#$%^&*()_+'

print(Character.Upper_char, sep="\t", end = " ")
print(Character.Low_char, sep="\t", end = " ")
print(Character.num, sep="\t", end = " ")
print(Character.special_symbol)
'''     


'''
# Hierarchical Inheritance
#   > 
#   > Diagram :
#            | Parent Class | 
    ________________|_________________
    |               |                |
Child Class1   Child Class2      Child Class3
# Syntax:
    class A:
        // Block
    Class B(A):
        // Block
    Class C(A):
        // Block
'''


'''
>
class A:
    a = 10
    b = 20

class B(A):
    c = 30

class C(A):
    d = 40

print(A.a, A.b)
print(B.c, B.a, B.b)
print(C.a, C.b, C.d)
'''



# WAP to showcase hierarchical inheritance 
class ContactList:
    Catalog = ["Shivam", "Rohit", "Shubham", "Manav", "Manas", "Vishal"]

    def __init__(self):
        self.contacts = ContactList.Catalog


class Whatsapp(ContactList):
    def __init__(self, message):
        super().__init__()
        self.message = message

    def send_message(self, member):
        if member in self.contacts:
            print(f"Message sent to {member}: {self.message}")
        else:
            print("Member not found in contacts.")


# Main program
print("Available Contacts:", ContactList.Catalog)

message_input = input("Enter the message: ")
member_input = input("Enter the member name: ")

# Create Whatsapp object
chat_session = Whatsapp(message_input)
chat_session.send_message(member_input)