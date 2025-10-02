'''
# Behaviors of Python
# In python we want to deal with real time scenarios we use Oops concept but Oops has some properties like 
    ## Encapsulation
    > It is a fundamental of python where you have the data, method within a single unit.
    > It Restrict, access the variable and methods directly and prevent accidental data modification.
    > To give security we use three types of Access Specifiers which are listed below
        # ? Public
            > It is a access specifier where we don't have any restrictions to access the data inside or outside of the class.
        # ? Protected
            > It is a access specifier where we give semi-protection to members, method inside the class.
            > To use protected we use single underscore followed with Variable.
            > To modify protected member syntax: self._variable = new
        # ? Private
            > It is a access specifier where we give full protection to members / class properties,
                which can accessible by the person who has given the security.
            > To use private we use double underscore followed with Variable.
            > To modify private member syntax: self.__variable = new
            # Accessing Class
                ClassName._ClassName__VariableName;
            # Accessing Object
                ObjectName._ClassName__VariableName;
            # Method
                ObjectName/ClassName._ClassName__VariableName;

    ## Inheritance
    ## Abstraction
    ## Polymorphism
'''


# Public
'''
>
class School:
    School_name = "Good Samaritan"
    Affilation = 'CBSE'
    location = "Jasola"

    def __init__(self,name, admNo, Class):
        self.name = name
        self.admNo = admNo
        self.Class = Class

    def display(self):
        print(self.name, self.admNo, self.Class)

    @classmethod
    def details(cls):
        print(cls.School_name, cls.Affilation, cls.location)

Stud1 = School("Satyam", 1450, "Nursery") 
Stud1.display()    
School.details()
'''


# Protected
'''
>
class Revenge:
    op = "Sindoor"
    oploc = "POK"
    # opplan = 'Military'
    _opplan = 'Military'


    def __init__(self, name, unit, _rank, _loc):
        self.name = name
        self.unit = unit
        # self.rank = rank
        self._rank = _rank
        self.loc = _loc
    
    def disp_obj(self):
        # print(self.name, self.unit, self.rank, self.loc)

        # print(self.name, self.unit, self._rank, self.loc)

        print(self.name, self.unit)

    @classmethod
    def disp_cls(cls):
        print(cls.op, cls.oploc)

        # print(cls.op, cls.oploc, cls._opplan)

        # print(cls.op, cls.oploc, cls.opplan)

    @staticmethod
    def greet():
        print("Jai Ho!!")   

    # def disp_Imp(self):
        # print(self.name)
        # print(self.rank)
        # print(self._rank)

    def _disp_Imp(self):
        print(self.name)
        # print(self.rank)
        print(self._rank)

Cand1 = Revenge("Vikram Batra", "Army", "Lieutenant", "Kargil")
Cand2 = Revenge("Amrita Shergill", "Air Force", "Sqn leader" ,"Pathankot")
Cand1.disp_obj()
Revenge.disp_cls()
# Cand1.disp_Imp()
Cand1._disp_Imp()
Revenge.greet()
print(revenge._opplan)
print(Cand1._rank)
Cand1._rank = 'Major'
print(Cand1._rank)
Cand1._disp_Imp()

'''

# Private
'''
>
class Company:
    cname = 'Google'
    cloc = 'California'
    __cprofit = '70%' # Private member
    _cCEO = 'Aman Sahil'   # Protected member

    def __init__(self, name, phno, addr, email, qual, skill):
        self.name = name
        self.__phno = phno
        self.__addr = addr
        self.email = email
        self.qual = qual
        self.skill = skill
    
    def disp_obj(self):
        print(self.name, self.email, self.qual, self.skill)

    @classmethod
    def disp_cls(cls):
        # print(cls.cname, cls.cloc, cls.cprofit, cls._cCEO)

        # print(cls.cname, cls.cloc, cls._cCEO)

        print(cls.cname, cls.cloc)
    
    def __disp_phno_addr(self):
        print("Phone No: ", self.__phno,"\n Address is:" ,self.__addr)


Company.disp_cls()
ob1 = Company('Puneet',9773931084, 'Lakshmi Nagar', 'Puneet@nic.in', 'MCA', 'Python dev')
ob1.disp_obj()
print(Company._cCEO)
print(Company._Company__cprofit)
print(ob1._Company__phno)
print("Address is: ", ob1._Company__addr)
ob1._Company__disp_phno_addr()

'''

# Make a bank 
class Bank:
    BankName = 'Indian Bank'
    Bloc = 'Jasola Vihar'
    __BCode = "IND1450"

    def __init__(self, name, email, phno, AccNo, Cvv, MPIN, loc):
        self.name = name
        self.email = email
        self.phno = phno
        self.AccNo = AccNo
        self.__Cvv = Cvv
        self.__MPIN = MPIN
        self.loc = loc

    def disp_obj(self):
        print(self.name, self.email, self.phno, self.AccNo, self.loc)

    @classmethod
    def disp_cls(cls):
        print(f"Bank Name: {cls.BankName}")
        print(f"Bank Location: {cls.Bloc}")
        print(f"Bank Code: {cls.__BCode}")

    def __show_cvv_mpin(self):
        print(f"Cvv is: {self.__Cvv}")
        print(f"MPIN is: {self.__MPIN}")


Bank.disp_cls()
c1 = Bank("Hitesh", "hitesh646@gmail.com", 9310314476, 53090951298, 377, 9773, "Sarita Vihar")
c2 = Bank("Alexa", "alex64@gmail.com", 9310324576, 51090951298, 179, 1450, "Shaheen Bagh")
c1.disp_obj()
c2.disp_obj()
print(Bank._Bank__BCode)
print(f"Customer CVV: {c1._Bank__Cvv}")
c1._Bank__show_cvv_mpin()