# f String 
letter="hey my name is {1} and i live in {0}"
country="India"
Name="Vaibhav"

print(letter.format(country, Name))

print(f"hey my name is{Name} and I live in{country}")

print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")

price=49.99999
txt=f"For only rs{price:2f}dollers"
print(txt)

print(txt.format())

print(type(f"{2*30}"))

# docString

def square(n):
    '''Take in a number n, returns the square of n'''

    print(n**2)
square(5)   
print(square.__doc__)

# Recursion method

# factorial(7) = 7*6*5*4*3*2*1
# factorial(6) = 6*5*4*3*2*1
# factorial(5) = 5*4*3*2*1
# factorial(4) = 4*3*2*1
# factorial(0) = 1

# factorial(n)=n*factorial(n-1)
def factorial(n):
    if(n==0 or n==1):
        return 1;
    else:
        return n*factorial(n-1)
print(factorial(5))  
# 5 * factorial(4)
# 5 * 4 * factorial(3)
# 5 * 4 * 3 * factorial(2)
# 5 * 4 * 3 * 2 * factorial(1)
# 5 * 4 * 3 * 2 * 1

# Quick Quiz:write a program to write fibonacci series
# f(0) = 0
# f(1) = 1
# f(2) = f(1) + f(0)
# f(n) = f(n-1) + f(n-2)

# 0 1 1 2 3 5 8....
def factorial(n):
    if(n==0 or n==1):
        return 1;
    else:
        return n+factorial(n-1)
print(factorial(0))  
print(factorial(1))  
print(factorial(2))  
print(factorial(3))  
print(factorial(4))  
print(factorial(5))  
print(factorial(6))  
print(factorial(7))  
print(factorial(8))  