'''
# Class Methods
    > In this method we deal with class members where we access the data, modify the data.
    > As per python standard anything related to class we use "cls" with decorator "@classmethod" 
    > Syntax:
        def f_name(cls, variables)
            // block of code
    
    // Access                           |// modifying
    @classmethod                        |def f_name(cls, new):
    def f_name(cls):                    |   cls.variable = new
        print(cls.variables...)         |
'''

'''
> Illustration of Class methods
class Qspider:
    cname = 'Python'
    cloc='karol Bagh'
    ctrainer='Deepak'
    croom='C1'

    def __init__(self, name, pbno, email, addr, mode):
        self.name = name
        self.pbno = pbno
        self.email = email
        self.addr = addr
        self.mode = mode

    def disp_obj(self):
        print(self.name, self.pbno, self.email, self.addr, self.mode)

    def ch_mode(self, new):
        self.mode = new
    
    @classmethod
    def disp_cls(cls):
        print(cls.cname, cls.cloc, cls.croom, cls.ctrainer)

    @classmethod
    def ch_room(cls, new):
        cls.croom = new

ob1 = Qspider("Hemant", 9310314476, "analysis1450@gmail.com", "Karol Bagh", "Offline")
ob1.disp_obj()
ob1.disp_cls()
Qspider.disp_cls()
'''



'''
# Static Method
    > It is a method which don't belong to any class or object but act as a supportive method.
    > Due to fix nature we don't have to mention "cls", "self" into it.
    > To run static method we have to use decorator "@staticmethod".
    ## Syntax:
        @staticmethod
        def fun_name():
            // block of code
'''

'''
>
class Qspider:
    cname = 'Python'
    cloc='karol Bagh'
    ctrainer='Deepak'
    croom='C1'

    def __init__(self, name, pbno, email, addr, mode):
        self.name = name
        self.pbno = pbno
        self.email = email
        self.addr = addr
        self.mode = mode

    def disp_obj(self):
        print(self.name, self.pbno, self.email, self.addr, self.mode)

    def ch_mode(self, new):
        self.mode = new
    
    @classmethod
    def disp_cls(cls):
        print(cls.cname, cls.cloc, cls.croom, cls.ctrainer)

    @classmethod
    def ch_room(cls, new):
        cls.croom = new

    @staticmethod
    def greet():
        print("@Guten Morgan!!")

ob1 = Qspider("Hemant", 9310314476, "analysis1450@gmail.com", "Karol Bagh", "Offline")
ob1.disp_obj()
ob1.disp_cls()
Qspider.disp_cls()
ob1.greet()
Qspider.greet()
'''


'''
> WAP to create bank with respective attributes but create two method withdrawal and deposit
class bank:
    bname = 'RBI'
    bloc = 'New Delhi'

    def __init__(self,name, addr, pbno, email, accno, bal):
        self.name = name
        self.addr = addr
        self.pbno = pbno
        self.email = email
        self.accno = accno
        self.bal = bal

    def display(self):
        print(self.name, self.addr, self.pbno, self.email, self.accno, self.bal)

    @classmethod
    def disp_cls(cls):
        print(cls.bname, cls.bloc)

    def deposit(self, new):
        self.bal = self.add(self.bal, new)

    def withdrawal(self, new):
        if new > self.bal:
            print("Insufficient Balance")
        else:
            self.bal = self.sub(self.bal, new)

    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def sub(a, b):
        return a - b

ob1 = bank("Rahul", "Moti Bagh", 9773931084, 'abc@gmail.com', 50350951932, 4700)
ob1.display()

ob1.deposit(300)
ob1.display()

ob1.withdrawal(1750)
ob1.display()
'''




# WAP to create library with methods Issue and Return
'''
> 
class Library:
    Book_collection = {
        "Python": 20,
        "Html": 15,
        "Java": 17,
        "Manual Testing": 10,
        "JavaScript": 12
    }
    Librarian = 'Anirban'

    def __init__(self, name, email, pbno, IssueDate, ReturnDate):
        self.name = name
        self.email = email
        self.pbno = str(pbno)  # phone number as string
        self.IssueDate = IssueDate
        self.ReturnDate = ReturnDate

    def details(self):
        print("Member Details:")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.pbno}")
        print(f"Issue Date: {self.IssueDate}")
        print(f"Return Date: {self.ReturnDate}")

    @classmethod
    def Issue(cls, book_name):
        if book_name in cls.Book_collection and cls.Book_collection[book_name] > 0:
            cls.Book_collection[book_name] -= 1
            print(f"Book issued: {book_name}")
        else:
            print(f"Book '{book_name}' not available.")

    @classmethod
    def Return(cls, book_name):
        if book_name in cls.Book_collection:
            cls.Book_collection[book_name] += 1
            print(f"Book returned: {book_name}")
        else:
            print(f"Book '{book_name}' not recognized.")

    @classmethod
    def disp_cls(cls):
        print("\n Book Collection:")
        for book, qty in cls.Book_collection.items():
            print(f"{book}: {qty} copies")
        print(f"Librarian: {cls.Librarian}")

# ---------------------
# Usage Example
# ---------------------

ob1 = Library("Hemant", 'analysis1450@gmail.com', '9310314476', '01-01-2023', '01-02-2023')
ob1.details()

# Issue and Return
Library.Issue(str(input("Enter book name to be issued: ")))
# Display updated library
Library.disp_cls()

Library.Return(str(input("Enter book name to be returned: ")))
# Display updated library
Library.disp_cls()
'''


'''
>
class lib:
    book_dic = ['python': 10, 'java': 12, 'sql': 30, 'django': 5, 'DS': 20]
    
    def __init__(self, name, sid, pbno, email, book=[]) :
        self.name = name 
        self.sud = sid 
        self.pbno = pbno 
        self.email = email
        self.book = book 

    def disp_obj(self):
        print(self.name, self.sid, self.pbno, self.email, self.book)

    def issue_book(self):
        bn = input("Enter the book name: ")
        if bn in self.book_dic and self.book_dic[bn] > 0:
            self.book+=[bn]
            self.book_dic[bn]-=1
        else:
            print("Not Available")

    def return_book(self):
        bn = input("Enter the book: ")
        self.book.remove(bn)
        self.book_dic[bn]+=1

obj = lib('kunal', 345, 9873222113, 'kunal@gmail.com')
obj.disp_obj()
obj.issue_book()
obj.disp_obj()
print(lib.book_dic)
obj.return_book()
obj.disp_obj()
print(lib.book_dic)
'''

# Flipkart
'''
>
class Flipkart:
    Collection = {
        "Tv" : [20000, 10],
        "Mobile": [150000, 20],
        "Clothes" : [20000, 10],
        "Headphone" : [1000, 10]
    }

    def __init__(self, name, email, pbno, addr, AddToCart=[], removeFromCart=[]):
        self.name = name
        self.email = email
        self.pbno = pbno
        self.addr = addr
        self.AddToCart = AddToCart
        self.removeFromCart = removeFromCart

    def disp_obj(self):
        print(self.name, self.email, self.pbno, self.addr, self.AddToCart)

    def add_to_cart(self):
        bn = input("Enter the Item name: ")
        if bn in self.Collection and self.Collection[bn][1] > 0:
            self.AddToCart+=[bn]
            self.Collection[bn][1]-=1
        else:
            print("Not Available")

    def remove_from_cart(self):
        bn = input("Enter the Item: ")
        self.AddToCart.remove(bn)
        self.Collection[bn][1]+=1

    @classmethod
    def disp_cls(cls):
        print(cls.Collection)
        
obj = Flipkart('kunal', 'kunal@gmail.com', 9873222113, 'New Delhi')
obj.disp_obj()

obj.disp_cls()
obj.add_to_cart()
obj.disp_cls()
obj.disp_obj()

# obj.remove_from_cart()
# obj.disp_cls()
'''



# Add two numbers using class, static and object method
# Using Object
'''
>
class Add:
    def __init__(self, num1, num2, afterAdd = 0):
        self.num1 = num1
        self.num2 = num2
        self.afterAdd = afterAdd
    
    def num(self):
        self.afterAdd = self.num1 + self.num2
        print("First Number: ", self.num1,"Second Numner: ", self.num2,"Additon is:" ,self.afterAdd)

obj = Add(12, 13)
obj.num()

'''


# Using Static Method
'''
>
class Sum:
    def __init__(self, num1, num2, afterAdd=0): 
        self.num1 = num1
        self.num2 = num2
        self.afterAdd = afterAdd 
    def display(self):
        # Corrected:  Access the static method correctly and include self in the call
        print("First Number: ", self.num1, "Second Number: ", self.num2, "Addition is:", Sum.afterAdd(self.num1, self.num2))

    @staticmethod
    def afterAdd(a, b):
        return a + b

obj = Sum(12, 13)
obj.display()

'''


'''
>
class ADD:
    def addition(self, a, b):
        return a + b

    @classmethod
    def add(cls, a, b):
        return a + b
    
    @staticmethod
    def sum(a, b):
        return a + b

ob = ADD()
print(ob.addition(12, 13))
print(ob.add(12, 13))
print(ADD.sum(12, 13))
'''