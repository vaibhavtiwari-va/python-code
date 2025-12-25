import time

def UsingWhile():
    i=0
    while i<500: 
     i= i+1
     print(i)

def Usingfor():
   for i in range(500):
      print(i)

init= time.time()  
Usingfor()    
t1= time.time()- init
init= time.time()
UsingWhile()
print(time.time() - init)
print(t1)

print(4)
time.sleep(3)
print("this is printed after 3 seconds")

t=time.localtime()
formatted_time=time.strftime("%Y-%M-%D %H:%M:%S" ,t )

print(formatted_time)
