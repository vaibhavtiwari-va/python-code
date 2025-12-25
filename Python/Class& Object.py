class Person:
    Name= "vaibhav"
    occupation = "machine developer"
    networth= 9
    def info(self):
        print(f"{self.Name} is a {self.occupation}")

a = Person()
print(a.Name)
print(a.occupation)

b = Person()
c = Person()

a.name = "Shubham"
a.occupation = "Accountant"

b.name = "Nitika"
b.occupation = "HR"

print(a.name, a.occupation)
a.info()
c.info()
b.info()