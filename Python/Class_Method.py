class Employee:
    company= "Apple"
    def show( self):
        print(f"The name is {self.name} and comapny is {self.company}")

    @classmethod
    def changecompany(cls, newCompany):
        cls.company=newCompany



e1=Employee()
e1.name ="Vaibhav"
e1.show() 
e1.changecompany("google")
e1.show()
print(Employee.company)    


class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary


    @classmethod
    def fromstr(cls,string):
        return cls(string.split("-")[0],int(string.split("-")[1]))    
        
e1=Employee("Vaibhav",12000)
print(e1.name)
print(e1.salary)

string="John-12000"
e2=Employee.fromstr(string)
print(e2.name)
print(e2.salary)


class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    @classmethod
    def from_string(cls,string):
        name ,age=string.split(',')
        return cls(name, int(age))

Person=Person.from_string("tiwari,21")
print(Person.name ,Person.age)
