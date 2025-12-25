# x=[1,2,3]

# print(dir(x))
# print(x.__add__)

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age


# p=Person("johan",45)
# print(p.__dict__)

# print(help(Person))

# Super Keyword

class Employee:
    def __init__(self,name , id):
        self.name=name
        self.id=id


       
class Programmer(Employee):
    def __init__(self, name, id,lang):
        super().__init__(name, id)
        self.lang=lang


r=Employee("Rohan","874")
E=Programmer("Vaibhav","309","java")
print(r.name)
print(r.id)
print(E.name)
print(E.id)
print(E.lang)

        