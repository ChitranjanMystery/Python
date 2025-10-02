#calculator
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if a==0 or b==0:
        print("not possible")
    return a/b

NUM1_PROMPT = "enter num1: "
NUM2_PROMPT = "enter num2: "

while True:
    print('''
choose an option:
          press 1 for addition
          press 2 for subtraction
          press 3 for multiplication
          press 4 for division''')
    
    n=int(input("enter your preference:"))
    if n==1:
        a=float(input(NUM1_PROMPT))
        b=float(input(NUM2_PROMPT))
        print(add(a,b))
    elif n==2:
        a=float(input(NUM1_PROMPT))
        b=float(input(NUM2_PROMPT))
        print(subtract(a,b))
    elif n==3:
        a=float(input(NUM1_PROMPT))
        b=float(input(NUM2_PROMPT))
        print(mul(a,b))
    elif n==4:
        a=float(input(NUM1_PROMPT))
        b=float(input(NUM2_PROMPT))
        print(div(a,b))

    next= input("want to continue press(yes/no):")
    if next=='no':
        break
