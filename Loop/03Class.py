'''
@Notes:
# Difference between while and for loop

# In while loop we need to initialize and update to run the loop. It is a controlled loop.
# In for loop we doesn't need to initialize or update to run the loop. It will automatically take as per collection.

# In while loop always goes for infinite loop until the condition becomes false.
# In for loop we have to mention the collection. (It's a finite loop)

# In while loop we can't go with set and dictionary problems.
# In for loop we can go with set and dictionary problems. since it will automatically take as per collection. (taking as variable)


# While loop is less efficient than for loop.
# For loop is more efficient than while loop.

# Collection - List, Tuple, String, Set, Dictionary, range.
'''

'''
## Intermediate termination loop(As per authorization)
This are the intermediate termination loop where we cut or broke the running loop as per user request.
To cut or terminate the loop we use terms like break, continue, pass.
@ Break
    # It's used to terminate the loop.
    # It is keyword which is used to terminate the following loop at the given condition or request.
    # Here we exits the running loop.

    # To terminate the loop
    # Syntax: break
'''

# for i in range(1,11):
#     print(i, end='')
#     break


# for i in range(1,11):
#     print(i, end=' ')
#     if i == 5:
#         break


# for i in range(1,11):
#     if i == 5 and i==7:
#         break
#     print(i, end=' ')



# for i in range(1,11):
#     if i == 5 or i == 7:
#         break
#     print(i, end=' ')



# WAP to check the valid email entered by the user
# user_id = "analysis1450@gmail"
# while True:
#     user_email = input("Enter the email: ")
#     if user_email == user_id:
#         print("Welcome user", user_id[0:8])
#         break
#     else:
#         print("Invalid email")



# WAP to develop a Casino game
# bet_number = 10

# while True:
#     user_number = int(input("Enter the number(1-50): "))
#     if user_number == bet_number:
#         print("You won")
#         break
#     else:
#         print("You lost, try again")


# Check whether the number is prime or not
# num = int(input("Enter the number: "))
# for i in range(2, num):
#     if num % i == 0:
#         print("Not prime")
#     else:
#         print("Prime")
#         break

# Alternate,

# num = int(input("Enter the number: "))  
# for i in range(2, num):
#     if num % i == 0:
#         print("Not prime")
#         break
# else:
#     print("Prime")




# WAP to check whether the list is homogenous or heterogenous
# a = [1,2,3,5,"a"]

# for i in range(1, len(a)): 
#     if not isinstance(a[0], type(a[i])):
#         print("Heterogenous")
#         break
# else:
#     print("Homogenous")



# a = eval(input("Enter the list: "))
# for i in a:
#     if type(i) != type(a[0]):
#         print("Heterogenous")
#         break
# else:
#     print("Homogenous")




"""
# Continue
    # It's used to skip the following loop at the given condition or request.
    # It is keyword which is used to skip the following loop at the given condition or request.
    # Here we exits the running loop.
    # Syntax: continue
"""



# for i in range(1,11):
#     if i == 5 or i == 7:
#         continue
#     print(i, end=' ')



# Extract all uppercase characters from the string
# s = "Hello World"
# op = ""
# for i in s:
#     if i >= 'a' and i <= 'z':
#         continue
#     elif i >= 'A' and i <= 'Z':
#         op += i
# print(op)



# print all even numbers from 1 to 100
# for i in range(2,101,2):
#     if i%2 != 0:
#         continue
#     else:
#         print(i,end=" ")



# WAP to extract integers from the list
# a = [1,2,"Hello",3,4,"World",5]
# op = []
# for i in a:
#     if not isinstance(i, int):
#         continue
#     else:
#         op.append(i)
# print(op)



"""
# Pass
    # It's a keyword to make an invalid or void block to void blocks which are not defined.
    # Syntax: pass
"""

# a = 10
# if a==10:
#     pass



## *Nested For Loop
"""
    When same set of instruction again and again into collection we use looping but if a for loop inside another for loop that loop is known as Nested For Loop.
    It is possible to have n number of nested loop inside a loop.
    We have to use different variable name for every collection in the loop but we can traverse the same collection.

    Syntax:
        for var1 in collection:
            for var2 in collection:
                Body of the loop
                Increment or decrement  

    Flow Diagram:
        Initialization
        Condition
            True
                Body of the loop
                Increment or decrement
                Condition
                    True
                        Body of the loop
                        Increment or decrement
                        Condition
                            False
                                Exit
                    False
                        Exit

            False
                Exit
"""


# for i in range(1,11,3):
#     for j in range(2,15,2):
#         print(i,j)



# for i in range(1,11,3):
#     for j in "Python":
#         print(i,str(i)+j)





# WAP 
# a = "How are you all".split()
# # op = [1,2,2,1]
# op = []
# for i in a:
#     cnt=0
#     for j in i:
#         if j in "aeiouAEIOU":
#             cnt+=1
#     op.append(cnt)
# print(op)

            


# WAP to get factorial of numbers from 1 to 10 in a list
# op = []
# for i in range(1,11):
#     fact = 1
#     for j in range(1,i+1):
#         fact *= j
#     op.append(fact)
# print(op)
