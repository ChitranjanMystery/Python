# WAP to print the first 10 multiples of number using generators and stored in a list
'''
> This code defines a generator function that yields the first 10 multiples of a given number.
> The generator function `multiples_of_number` takes an integer `n` as input and yields the multiples of `n` from 1 to 10. The example usage demonstrates how to call this function and convert the generator output into a list.

def multiples_of_number(n):
    """Generator function to yield the first 10 multiples of a number."""
    for i in range(1, 11):
        yield n * i

# Example usage
number = 5
multiples = list(multiples_of_number(number))
print(multiples)
'''


# WAP to print all prime number between 1 to 1000
'''
> This code defines a generator function that yields prime numbers between 1 and 1000.

def prime_number():
    for num in range(2, 1001):
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            yield num

for num in prime_number():
    print(num, end=" ")
'''


'''
> This code defines a function `prime_number` that checks if a number is prime and a generator function `is_prime` that yields all prime numbers between 1 and 1000.
def prime_number(num):
    if num < 2:
        return "Not Prime"
    for i in range(2, num):
        if num % i == 0:
            return "Not Prime"
    return "Prime"

def is_prime():
    for i in range(1, 1001):
        if prime_number(i) == "Prime":
            yield i

# Print all prime numbers from 1 to 1000
# for num in is_prime():
#     print(num, end=" ")

print(list(is_prime()))
'''



# WAP to print all the perfect numbers between 1 to 1000
'''
> This code defines a generator function that yields perfect numbers between 1 and 1000.
> A perfect number is a positive integer that is equal to the sum of its proper positive divisors, excluding the number itself.
> The example usage demonstrates how to call this function and print the perfect numbers.


def perfect_number(num):
    sum = 0
    for i in range(1, num):
        if num % i == 0:
            sum += i
    # Check if the sum of divisors is equal to the number itself
    if sum == num:
        return "Perfect Number"
    else:
        return "Not Perfect Number" 

def is_perfect():
    for i in range(1, 1001):
        if perfect_number(i) == "Perfect Number":
            yield i

# Print all perfect numbers from 1 to 1000  
for num in is_perfect():
    print(num, end=" ")
'''
    

'''
> This code defines a generator function that yields perfect numbers between 1 and 1000.
def perfect_number():
    for num in range(1, 1001):
        sum = 0
        for i in range(1, num):
            if num % i == 0:
                sum += i
        if sum == num:
            yield num

for num in perfect_number():    
    print(num, end=" ")
'''


# WAP to print all the Fibonacci numbers between 1 to 1000
'''
> This code defines a generator function that yields Fibonacci numbers between 1 and 1000.
> The Fibonacci sequence is a series of numbers in which each number is the sum of the two preceding ones, usually starting with 0 and 1.


def fibonacci_number():
    a, b = 0, 1
    while a <= 1000:
        yield a
        a, b = b, a + b

for num in fibonacci_number():
    print(num, end=" ")
'''


# Using Recursion
'''
> This code defines a recursive function that calculates Fibonacci numbers.
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
print("Fibonacci numbers between 1 to 1000:")
for i in range(0, 1001):
    if fibonacci(i) <= 1000:
        print(fibonacci(i), end=" ")
    else:
        break

'''



# WAP to print all the strong numbers between 1 to 1000
'''
> This code defines a function `strong_number` that checks if a number is strong and a generator function `is_strong` that yields all strong numbers between 1 and 1000.
def strong_number(num):
    sum = 0
    temp = num
    while temp > 0:
        fact = 1
        r = temp % 10
        for i in range(1, r + 1):
            fact *= i
        sum += fact
        temp //= 10
    if num == sum:
        return "Strong Number"
    else:
        return "Not Strong Number"  

def is_strong():    
    for i in range(1, 1001):
        if strong_number(i) == "Strong Number":
            yield i

for num in is_strong():
    print(num, end=" ")

'''

'''
> This code defines a generator function that yields strong numbers between 1 and 1000.
def strong_number():
    for num in range(1, 1001):
        sum = 0
        temp = num
        while temp > 0:
            fact = 1
            r = temp % 10
            for i in range(1, r + 1):
                fact *= i
            sum += fact
            temp //= 10
        if num == sum:
            yield num  

for num in strong_number():
    print(num, end=" ")
'''



