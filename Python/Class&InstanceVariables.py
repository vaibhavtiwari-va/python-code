class  Employee:
    companyname= "Apple"
    noofemployess=0
    def __init__(self, name):
        self.name=name
        self.raise_amount=0.02
        Employee.noofemployess +=1


    def showdetails(self):
        print(f"The name of the Employee is {self.name} and the raise amount is {self.noofemployess} sized {self.companyname} is {self.raise_amount}")

# Emplouee details (emp1)
emp1=Employee("Harry")
emp1.showdetails()
emp1.raise_amount=0.02
emp1.companyname="Apple India"
Employee.companyname="Google"
print(Employee.companyname)

emp2=Employee("vaibhav")
emp2.companyname="Nestle"
emp2.showdetails() 
