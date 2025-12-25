class Employee():
    def __init__(self, name, id):
        self.name=name
        self.id=id

    def showdetails(self):
        print(f"the name of employee with {self.id} is {self.name}")    

class Programmer(Employee):
    def showlanguage(self):
        print("the default language is pyhton")


e=Employee("Rohan das",56)
e1=Programmer("harry",45)
e1.showlanguage()
e.showdetails() 
e1.showdetails()       