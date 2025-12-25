# a= input("enter the number : ")
# print(f"multiplication of  { a}table is:")

# try:
#    for i  in range(1,11):
#       print(f"{int(a)} X {i} = {int(a)*i}")
# except:
#    print("invalid value")

# print("Some imp lines of code")
# print("End of program")         

try:
    num= int(input("enter the number"))
    a=[6,3]
    print(a[num])

except ValueError:
    print("Number entered is not an integer.")
    
except IndexError:
  print("Index Error")


# finally exception handeling
def funct1():
   try:
      l=[1,5,6,7]
      i=int(input("Enter The Index : "))
      print(l[i])
      return 1
   except:
      print("some error occured")
      return 0
   finally:
      print("Iam always executed")

x=funct1()
print(x)     

# costum error

a=int(input("enter the value between 5 and 9 : "))


if(a<5  or a>9):
  raise ValueError("Value should be between 5 and 9")