# class Person:
#     def __init__(self,name,occ):
#         print(f"hey iam a person")
#         self.name=name
#         self.occ=occ
#     def info(self):
#         print(f"{self.name} is a {self.occ}")

# a=Person("Vaibhav","Developer")
# b=Person("divya","HR")
# a.info()  
# b.info()

# print(a.occ)  
# print(a.name) 
# a.name="divya"
# b= Person()
# a.occ="HR"
# print(a.occ)
# print(a.name)
# a.info()

# decorators

def greet(fx):
    def mfx(*args, **kwargs):
        print("good morning")
        fx(*args, **kwargs)
        print("thanks for using this function")
    return mfx    

@greet
def hello():
    print("hello")

@greet
def add(a,b):
    print(a+b)   

hello()   
add(1,4)