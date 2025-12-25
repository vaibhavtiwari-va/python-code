import time
timestamp=time.strftime('%H :%M:%S %p')
# hour= int(time.strftime('%H'))

hour=int(input("Enter Your  Hour :" ))


if(hour>=0 and hour<12):
    print("Good Morining sir")

elif(hour>=12 and hour<17):
    print("Good afternoon sir")
elif(hour>=17 and hour< 0):
   print("Good evening sir")
    




# https://docs.python.org/3/library/time.html#time.strftime
