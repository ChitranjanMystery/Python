'''
# OOPs - Class and Object
# OOPs stands for Object-Oriented Programming. It is a programming paradigm that uses "objects" to design software.
    > It is nothing but relation between class and objects.
    > It is a way of structuring a program by bundling related properties and behaviors into individual objects.
    > It is a way of organizing code into reusable components.
    > It is a way of modeling real-world entities and their interactions.
    > It is a way of creating modular and maintainable code.

    ? Syntax: class ClassName:
                property1 = value1
                property2 = value2
                def method1(self, arg1, arg2):
                    # method body
            
            obj = ClassName()
            obj.method1(arg1, arg2)

# Class - A class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
    > It is a blueprint for the operations and data of the object.
    > It is a collection of data and methods that operate on that data.
    > It is a user-defined data type that represents a real-world entity.
    > It is a template for creating objects.
    > It is a way of grouping related data and functions together.

# Object - An object is an instance of a class. It is created from the class and has its own state and behavior.
    > It is a real-world entity that has state and behavior.
'''


'''
> Example of a class and object
class demo:
    pass

obj = demo()
print(type(obj))  # <class '__main__.demo'>
print(obj)  # <__main__.demo object at 0x7f8c4c2e3d90>
print(obj.__class__)  # <class '__main__.demo'>

'''


'''
> Example of a class with attributes and methods
class AutoMobile:
    cname = "Aston Martin"
    model = "DB11"
    year = 2023
    color = "Black"
    price = 20000000

car = AutoMobile()
print(car.cname, car.model, car.year, car.color, car.price)
# Output: Aston Martin DB11 2023 Black 20000000

'''


'''
>
class Zoo:
    a = 'alpka'
    b = 'black panther'
    c = 'cat'

luvOne = Zoo()
luvTwo = Zoo()
print(luvOne.a, luvOne.b, luvOne.c)  # Output: alpka black panther cat
print(luvTwo.a, luvTwo.b, luvTwo.c)  # Output: alpka black panther cat
print(Zoo.a, Zoo.b, Zoo.c)  # Output: alpka black panther cat
print("\n")

luvOne.a = 'alligator'
print(luvOne.a, luvOne.b, luvOne.c)  # Output: alligator black panther cat
print(luvTwo.a, luvTwo.b, luvTwo.c)  # Output: alpka black panther cat
print(Zoo.a, Zoo.b, Zoo.c)  # Output: alpka black panther cat
print("\n")

luvTwo.c = 'cheetah'
print(luvOne.a, luvOne.b, luvOne.c)  # Output: alligator black panther cat
print(luvTwo.a, luvTwo.b, luvTwo.c)  # Output: alligator black panther cheetah
print(Zoo.a, Zoo.b, Zoo.c)  # Output: alpka black panther cat
print("\n")

Zoo.b = 'black mamba'
print(luvOne.a, luvOne.b, luvOne.c)  # Output: alligator black panther cat 
print(luvTwo.a, luvTwo.b, luvTwo.c)  # Output: alligator black panther cheetah
print(Zoo.a, Zoo.b, Zoo.c)  # Output: alpka black mamba cat
print("\n")
'''



# Members of a class
# > It is a properties of OOps where we distinguish between class and object.
# > We have two types of members in a class:
#       1. Static members / Class members 
#       2. Instance members / Object members

# Static / Class members
# > This are the members which belongs to the class and not to the object. 
# > Which are fixed for the class.
# > These members are shared by all objects of the class.
# Eg. Bank : BankName, BankLocation, BankCode, BankBranchCode, BankIFSCCode, BankMICRCode, BankAccountNumber, BankAccountType, BankAccountBalance
# Eg. School: SchoolName, SchoolLocation, SchoolCode.

# Object members / Instance members
# > These are the members which belongs to the object and they are instance of the class but they are independent of each other.
# Eg. Bank: AccountHolderName, AccountHolderAddress, AccountHolderPhoneNumber, AccountHolderEmailID, AccountHolderDateOfBirth, AccountHolderGender, Account
# HolderNationality, AccountHolderOccupation, AccountHolderAnnualIncome, AccountHolderAccountType, AccountHolderAccountBalance.


'''
> 
class Bank:
    BankName = 'HDFC Bank'
    BankLocation = 'Pune'
    BankCode = '1234'
    BankBranchCode = '12345'
    BankIFSCCode = 'HDFC1234'

satyam = Bank()
satyam.name = 'Satyam'
satyam.address = 'Pune'
satyam.phone = '1234567890'
satyam.email = 'hIvZi@example.com'
satyam.dob = '01-01-2000'


nihit = Bank()
nihit.name = 'Nihit'
nihit.address = 'Pune'
nihit.phone = '1234567890'
nihit.email = 'hIvZi@example.com'
nihit.dob = '01-01-2000'


print(Bank.BankName, Bank.BankBranchCode, satyam.BankCode, Bank.BankIFSCCode, Bank.BankLocation)
print(satyam.name, satyam.address, satyam.phone, satyam.email, satyam.dob)
print(nihit.name, nihit.address, nihit.phone, nihit.email, nihit.dob)
'''


'''
> 
# WAP to create class Hospital with min 3 class members, 2 objects with 5 object member
class Hospital:
    HospitalName = 'Apollo Hospital'
    HospitalLocation = 'Pune'
    HospitalCode = '1234'


arun = Hospital()
arun.name = 'Arun'
arun.address = 'Kerala'
arun.phone = '1234567890'
arun.diagnose = 'Cancer'
arun.blood = 'O+'



vikash = Hospital()
vikash.name = 'Vikash'
vikash.address = 'Tamil Nadu'
vikash.phone = '1234567890'
vikash.diagnose = 'Heart Disease'
vikash.blood = 'O+'


print(Hospital.HospitalName, Hospital.HospitalLocation, Hospital.HospitalCode)
print(arun.name, arun.address, arun.phone, arun.diagnose, arun.blood)
print(vikash.name, vikash.address, vikash.phone, vikash.diagnose, vikash.blood)
'''




'''
# OOps with functions
    > It is a way of structuring a program by bundling related properties and behaviors into individual objects.
    > It is a way of organizing code into reusable components. 
'''

'''
> WAP to create class Bank with min 3 class members, 2 objects with 5 object member
class Bank:
    bname = "HDFC Bank"
    bcode = "1234"
    bbranchcode = "12345"
    bifsc = "HDFC1234"
    
    def getDetails(obj, name, address, phone, email, dob):
        obj.name = name
        obj.address = address
        obj.phone = phone
        obj.email = email
        obj.dob = dob


satyam = Bank()
Bank.getDetails(satyam, 'Satyam', 'Pune', '1234567890', 'hIvZi@example.com', '01-01-2000')
print(satyam.name, satyam.address, satyam.phone, satyam.email, satyam.dob)
print("\n")
devraj = Bank()
Bank.getDetails(devraj, 'Devraj', 'Pune', '1234567890', 'hIvZi@example.com', '01-01-2000')
print(devraj.name, devraj.address, devraj.phone, devraj.email, devraj.dob)
print("\n")
print({'BankName': Bank.bname, 'BankCode': Bank.bcode, 'BankBranchCode': Bank.bbranchcode, 'BankIFSCCode': Bank.bifsc})
print({'Name': satyam.name, 'Address': satyam.address, 'Phone': satyam.phone, 'Email': satyam.email, 'DOB': satyam.dob})

class Hospital:
    HospitalName = 'Apollo Hospital'
    HospitalLocation = 'Pune'
    HospitalCode = '1234'

    def det(obj,name, address, phone, diagnose, blood):
        obj.name = name
        obj.address = address
        obj.phone = phone
        obj.diagnose = diagnose
        obj.blood = blood

ob1=hospital()
ob2=hospital()

hospital.det(ob1, 'Arun', 'Kerala', '1234567890', 'Cancer', 'O+')
hospital.det(ob2, 'Vikash', 'Tamil Nadu', '1234567890', 'Heart Disease', 'O+')

print(ob1.name, ob1.address, ob1.phone, ob1.diagnose, ob1.blood)
print(ob2.name, ob2.address, ob2.phone, ob2.diagnose, ob2.blood)

'''


'''
# Class with Constructor
Constructor is a special method in Python that is called when an object is created from a class.
'''

'''
>
class bank:
    bname = "Indian Bank"
    bloc ='1234'
    bIFSC = 'HDFC1234'

    def __init__(self, name, address, phone, email, dob):
        self.name = None
        self.address = None
        self.phone = None
        self.email = None
        self.dob = None

ob1 = bank('Satyam', 'Pune', '1234567890', 'satyam@example.com', '01-01-2000')
ob2 = bank('Devraj', 'Pune', '1234567890', 'devra@example.com', '01-01-2000')


print(bank.bname, bank.bloc, bank.bIFSC)
print(ob1.name, ob1.address, ob1.phone, ob1.email, ob1.dob)
print(ob2.name, ob2.address, ob2.phone, ob2.email, ob2.dob)
'''


'''
>
class library:
    lname = 'Pune Library'
    lcode = '1234'
    laddress = 'Pune'
    ltime = '10:00 AM to 6:00 PM'

    def __init__(self, name, address, phone, email, dob, issueDate, returnDate):
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self.dob = dob
        self.issueDate = issueDate
        self.returnDate = returnDate

ob1 = library('Satyam', 'Pune', '1234567890', 'hIvZi@example.com', '01-01-2000', '01-01-2023', '01-02-2023')
ob2 = library('Devraj', 'Pune', '1234567890', 'hIvZi@example.com', '01-01-2000', '01-01-2023', '01-02-2023')

print(library.lname, library.lcode, library.laddress, library.ltime)
print(ob1.name, ob1.address, ob1.phone, ob1.email, ob1.dob, ob1.issueDate, ob1.returnDate)
print(ob2.name, ob2.address, ob2.phone, ob2.email, ob2.dob, ob2.issueDate, ob2.returnDate)
'''



# Methods:
    # They are the functions which are used to access, modify the members of the class and objects.
    # It is of three types:
        # 1. Object Method
                # > This methods are used to access, modify the attributes/members of the object. 
                # > To modify, accessing the objects we have to use self.
                # Syntax: 
                    # def method(self, arg1, arg2):
                        # # method body
                    
                # Accessing the object members:
                    # object.function_name/method_name()

                # Modifying the object members:
                    # object.function_name/method_name(value)

        # 2. Class Method
        # 3. Static Method


'''
>
class bank:
    bname = "Indian Bank"
    bloc ='1234'
    bIFSC = 'HDFC1234'

    def __init__(self, name, address, phone, email, dob):
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self.dob = dob

    def display(self):
        print(self.name, self.address, self.phone, self.email, self.dob)

    def modify_pbno(self, new):
        self.phone = new

ob1 = bank('Satyam', 'Pune', '1234567890', 'satyam@example.com', '04-06-2000')
ob2 = bank('Devraj', 'Hyderabad', '1234567890', 'devraj@example.com', '01-10-2010')

print(bank.bname, bank.bloc, bank.bIFSC)
ob1.display()
ob2.display()

ob1.modify_pbno('9876543210')
ob1.display()

'''

'''
>
class M9:
    RoomNo = 4
    FacultyName: 'Mr. Deepak'
    Duration: '1:00 PM to 3:00 PM'

    def __init__(self, name, course, MockRating):
        self.name = name
        self.course = course
        self.MockRating = MockRating

    def Stud_det(self):
        print(self.name, self.course, self.MockRating)
    
    def Modify_stud(self, new):
        self.MockRating = new


ob1 = M9('Satyam', 'Web Development', 2)
ob2 = M9('Devender', 'Python', 4)

#print(M9.FacultyName, M9.Duration, M9.RoomNo)
print(ob1.name, ob1.course, ob1.MockRating)
print(ob2.name, ob2.MockRating, ob2.course)

ob1.Modify_stud(5)
print(ob1.name, ob1.course, ob1.MockRating)
'''