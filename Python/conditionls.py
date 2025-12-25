a=int(input("Enter yor age: "))
print("your age is:",a)
# conditional operator
# >, <, <=, >=, ==, !=
print(a>18)
print(a<18)
print(a>=18)
print(a<=18)
print(a==18)
print(a!=18)


if(a>=18):
    print("You can drive")

else:
    print("you can not drive")

apple=210
bugdet=200
if(apple<=bugdet):
    print("Alexa! , add 1kg apple in the cart")
else:
    print("Alexa !, do not add to the cart")

num=int(input("enter the value of num: "))

if(num<0):
    print("number is negetive")

elif(num==999):
    print("it is a special number")

else:
    print("this is a positive Number")

print("I am Happy now ")


nums=6
if(nums<0):
    print("nums is negetive")
elif(nums>0):
   if(nums <=10):
       print("Number is betwwen 1-10")  
   elif( nums>10 and nums<=20 ):
       print("number is between 11-20")
   else:
       print("number is greater then 20")
else:
    print("number is zero")


# short-Hand If_Else
a=330000
b=3003

print("A") if a > b else print("=") if a==b else print("B")

c=9 if a< b else 0
print(c)
