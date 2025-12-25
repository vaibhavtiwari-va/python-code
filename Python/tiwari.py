def welcome():
    print("welcome to the program")

print(__name__)

if __name__ == "__main__":
    welcome()

x= 10 # global variable    

def my_function():
    global x
    x=5   # this will change The value of global x
    y=6    # local variable
    print(y) # this will give error because y is a local variable and local variable cannot acces outside the function  

my_function()
print(x)  # prints 5 
# print(y) # this will give error because y is a local variable and local variable cannot acces outside the function  