'''
## Inheritance
    > It is a properties of Oops where we deviate properties from one class to another class.
    > The class which deviates property to another class is known as Parent/Super/Base class.
    > The class which acquire the properties known as Child/Sub-Class/Derived class.
    # Diagram
            Property Deviation
             ______________              ______________
            |    Parent/   |             |   Child/    |
            |     Super/   |  ---------> | Sub-Class/  |
            |_____Base_____|             |___Derived___|

    We have 5 types of inheritance
    1. Single-level Inheritance
    2. Multi-level Inheritance
    3. Multiple Inheritance
    4. Hierarchical Inheritance
    5. Hybrid Inheritance
'''


'''
# Single-level Inheritance
    > It's an phenomenon where parent deviates its properties to the child class.
    > Syntax:
        Class A:
            // Properties of A
        
        Class B(A):
            // Properties of B / Attributes

        Diagram:    
             ______________              ______________
            |    Parent/   |             |   Child/    |
            |     Super/   |  ---------> | Sub-Class/  |
            |_____Base_____|             |___Derived___|
'''


'''
>
class A: # Parent
    a = 10
    b = 20

class B(A):  # Child
    c = 34
    d = 45

print(A.a, A.b)
print(B.c, B.d, B.a, B.b)
'''



# Constructor Chaining
# Syntax: super().__inti__(arg1, arg2, arg3,...)
# > It is a phenomenon where we deviate Constructor of a Class to another class is known as constructor chaining.

# Method Chaining
# Syntax: super().methodName()
# > It is a phenomenon where we deviate method of a Class to another class is known as method chaining.

'''
>
class OpenOnlineAccount:
    Bank_Name = "Indian Bank"
    Bank_IFSC = "INDBNK12030"
    Bank_location = "Sarita Vihar"

    def __init__(self, name, email, phno, addr):
        self.name  = name
        self.email = email
        self.phno = phno
        self.addr = addr

    def disp_obj(self) :
        print(self.name, self.email, self.phno, self.addr, end= " ")
        # print(f"Account Holder Name: {self.name}")
        # print(f"Customer Email: {self.email}")
        # print(f"Customer Phone No: {self.phno}")
        # print(f"Customer Address: {self.addr}")

    @classmethod
    def disp_cls(cls):
        print(cls.Bank_Name, cls.Bank_location, cls.Bank_IFSC)

#  ob1 = OpenOnlineAccount()

class Bank(OpenOnlineAccount):
    def __init__(self, name, email, phno, addr, PAN, Aadhar):
        super().__init__(name, email, phno, addr)    # Constructor Chaining
        self.PAN = PAN
        self.Aadhar = Aadhar

    def disp_obj(self):
        super().disp_obj()  # Method Chaining
        print(self.PAN, self.Aadhar)

ob1 = Bank('devraj','devraj@mospi.in', 9310314476, "Geeta Colony", "MAXR2450", 957324531976)
ob1.disp_obj()
print(ob1.__dict__)
'''




'''
>
class Questions:
    print("\n************* Welcome to the Contest... Space Analogy... ***************\n")

    questions = {
        1: "What is the name of the planet on which we live?",
        2: "Which is the largest planet in our solar system?",
        3: "Which is the hottest planet in our solar system?",
        4: "Which is the smallest planet in our solar system?",
        5: "Which is the coldest planet in our solar system?",
        6: "Which planet has the highest gravity?",
        7: "Number of moons the planet Jupiter has?",
        8: "Number of moons the planet Saturn has?",
        9: "Which is the most dense planet in our solar system?",
        10: "Which is the nearest planet to the sun?"
    }

    options = {
        1: "A. Mars\nB. Venus\nC. Earth\nD. Jupiter",
        2: "A. Saturn\nB. Jupiter\nC. Neptune\nD. Earth",
        3: "A. Mercury\nB. Mars\nC. Venus\nD. Jupiter",
        4: "A. Pluto\nB. Mercury\nC. Mars\nD. Venus",
        5: "A. Uranus\nB. Neptune\nC. Saturn\nD. Pluto",
        6: "A. Earth\nB. Jupiter\nC. Saturn\nD. Neptune",
        7: "A. 63\nB. 92\nC. 79\nD. 53",
        8: "A. 82\nB. 75\nC. 89\nD. 95",
        9: "A. Earth\nB. Jupiter\nC. Venus\nD. Saturn",
        10: "A. Venus\nB. Mars\nC. Mercury\nD. Earth"
    }

    answers = {
        1: "C. Earth",
        2: "B. Jupiter",
        3: "C. Venus",
        4: "B. Mercury",
        5: "A. Uranus",
        6: "B. Jupiter",
        7: "B. 92",
        8: "D. 95",
        9: "A. Earth",
        10: "C. Mercury"
    }

    balance = {i: i * 100 for i in range(1, 11)}


class Quiz:
    def __init__(self, name, phno, email):
        self.name = name
        self.phno = phno
        self.email = email
        self.score = 0

    def start_quiz(self):
        for i in range(1, 11):
            print(f"\nQ{i}: {Questions.questions[i]}")
            print(Questions.options[i])
            ans = input("Enter your answer (e.g., A. Mars): ").strip()

            if ans == Questions.answers[i]:
                print("✅ Correct Answer!")
                self.score += Questions.balance[i]
            else:
                print(f"❌ Wrong Answer! The correct answer was: {Questions.answers[i]}")
                break

    def display_result(self):
        print("\n****** Quiz Summary ******")
        print("Name  :", self.name)
        print("Phone :", self.phno)
        print("Email :", self.email)
        print("Score :", self.score)


# Execution
name = input("Enter your name: ")
phno = input("Enter your phone number: ")
email = input("Enter your email: ")

quiz_player = Quiz(name, phno, email)
quiz_player.start_quiz()
quiz_player.display_result()
'''




'''
# Multi-level Inheritance
    > It's a phenomenon where we deviate properties from one class to another class or parent to child in a multiple phases.
    > In this model the lower class has the properties of all the above classes.
    Syntax:
        Class A:
            // Code Block
        Class B(A):
            // Code Block
        Class C(B):
            // Code Block
        Class D(C):
            // Code Block

    Diagram:
    |Parent Class| --> |Child Class / Parent Class| ---> |Child Class/ Parent Class| ---> |Child class| 
'''


'''
>
class A:
    a = 10
    b = 40

class B(A):
    c = 'Hello'

class C(B):
    pass

class D(C):
    z = 'apple'
    p = 'pineapple'

print(A.a, A.b)
print(B.c, B.a, B.b)
print(C.a, C.b, C.c)
print(D.z, D.p, D.a, D.b, D.c)
'''



# WAP to create resume using Multi-level inheritance
'''
>
class TenthDetails:
    def __init__(self, name, email, phno, School_Name, year_of_passing, mark_obtained):
        self.name = name
        self.email = email
        self.phno = phno
        self.School_Name = School_Name
        self.year_of_passing = year_of_passing
        self.marks_obtained = mark_obtained

    def disp_obj(self):
        print(self.name, self.email, self.phno, self.School_Name, self.year_of_passing, self.marks_obtained, end = " ")


class TwelfthDetails(TenthDetails):
    def __init__(self, name, email, phno, School_Name, year_of_passing, mark_obtained, passing_year, marks):
        super().__init__(name, email, phno, School_Name, year_of_passing, mark_obtained) 
        self.passing_year = passing_year
        self.marks = marks

    def disp_obj(self):
        super().disp_obj()
        print(self.passing_year, self.marks, end = " ")


class Education(TwelfthDetails):
    def __init__(self, name, email, phno, School_Name, year_of_passing, mark_obtained, passing_year, marks, College_Name, Marks):
        super().__init__(name, email, phno, School_Name, year_of_passing, mark_obtained, passing_year, marks)
        self.College_Name = College_Name
        self.Marks = Marks

    def details(self):
        super().disp_obj()
        print(self.College_Name, self.Marks, end = " ")


# Create an object and call the correct method
Ravi = Education("Ravi", "Ravi@nic.in", 123456789, "Good Samaritan", 2018, "92%", 2020, "94%", "PGDAV College", "88%")
Ravi.details()
'''



'''
>
class PassengerDetails:
    def __init__(self, name, sex, email, phno):
        self.name = name
        self.sex = sex
        self.email = email
        self.phno = phno

    def details(self):
        print(self.name, self.sex, self.email, self.phno, end= " ")

class BookTrainSeat(PassengerDetails):
    def __init__(self, name, sex, email, phno, trainName, trainNo, Boarding_Station, Destination, ArrivingTime, DepartedTime):
        super().__init__(name, sex, email, phno)
        self.trainName = trainName
        self.trainNo = trainNo
        self.Boarding_Station = Boarding_Station
        self.Destination = Destination
        self.ArrivingTime = ArrivingTime
        self.DepartedTime = DepartedTime
    
    def details(self):
        super().details() or print(self.trainName, self.trainNo, self.Boarding_Station, self.Destination, self.ArrivingTime, self.DepartedTime, end = " ")

class Validation_of_ticket(BookTrainSeat):
    def __init__(self,name, sex, email, phno, trainName, trainNo, Boarding_Station, Destination, ArrivingTime, DepartedTime, ticket_validation, coach, berthNo):
        super().__init__(name, sex, email, phno, trainName, trainNo,Boarding_Station, Destination, ArrivingTime, DepartedTime)
        self.ticket_validation = ticket_validation
        self.coach = coach
        self.berthNo = berthNo

    def ticket_details(self):
        super().details() or print(self.ticket_validation, self.coach, self.berthNo, end = " ")

passenger1 = Validation_of_ticket("Priyaranjan", "M", "priyam1450@gmail.com", 9310314476, "Taj Express", 12562, "Tughlakbad", "Agra Cantt", "10:00 Am", "10: 20 Am", "CNF", "GS2", 54)
passenger1.ticket_details()
print(passenger1.__dict__)
'''




class Patient:
    def __init__(self, name, age, sex, email, phno, symptoms=None):
        if symptoms is None:
            symptoms = []
        self.name = name
        self.age = age
        self.sex = sex
        self.email = email
        self.phno = phno
        self.symptoms = symptoms

    def display(self):
        print("******** Patient Details **********")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Sex: {self.sex}")
        print(f"Email: {self.email}")
        print(f"Phone No: {self.phno}")
        print(f"Symptoms: {', '.join(self.symptoms)}")


class Doctor(Patient):
    def __init__(self, name, age, sex, email, phno, symptoms, diagnosis_time, disease_caused, prescription=None):
        super().__init__(name, age, sex, email, phno, symptoms)
        if prescription is None:
            prescription = []
        self.diagnosis_time = diagnosis_time
        self.disease_caused = disease_caused
        self.prescription = prescription

    def display(self):
        super().display()
        print("*********** Doctor Facilitation *************")
        print(f"Diagnosis Time Allotted: {self.diagnosis_time}")
        print(f"Disease Diagnosed: {self.disease_caused}")
        print(f"Prescription: {', '.join(self.prescription)}")


class AdminBlock(Doctor):
    def __init__(self, name, age, sex, email, phno, symptoms, diagnosis_time, disease_caused, prescription, to_pay, payment_mode, validation_of_payment):
        super().__init__(name, age, sex, email, phno, symptoms, diagnosis_time, disease_caused, prescription)
        self.to_pay = to_pay
        self.payment_mode = payment_mode
        self.validation_of_payment = validation_of_payment

    def display_details(self):
        super().display()
        print("*********** Billing *************")
        print(f"Amount to Pay: ₹{self.to_pay}")
        print(f"Payment Mode: {self.payment_mode}")
        print(f"Payment Status: {self.validation_of_payment}")


# Create patient object
patientOne = AdminBlock(
    "Satish", 28, "M", "satish@outlook.com", 8799789073,
    ["Acidity", "Fever", "Dehydration"],
    "06:00 PM", "Diarrhoea",
    ["Pantking 500mg", "Boiled Water", "ORS twice a day"],
    2000, "UPI", "Received"
)

patientOne.display_details()
print(patientOne.__dict__)