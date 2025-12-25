# computer=[1,0,-1]
# player=["s","w","G"]

# p=int(input("Enter your answer (0 for s, 1 for w, 2 for G): "))

# while p in range(3):
#     if p==computer.index(0):
#         print(f"win you choose: {player[p]}")
#     elif p==computer.index(1):
#         print(f"win you choose: {player[p]}")
#     elif p==computer.index(2):
#         print(f"win you choose: {player[p]}") 
#     else:
#         print("Invalid input")

#     p=int(input("Enter your answer (0 for s, 1 for w, -1 for G): "))              
import random

def check(comp,user):
    if (comp == user):
        return 0
    if (comp == 0 and user ==1):
        return -1
    if (comp ==1 and user ==2):
        return -1
    if (comp ==2 and user ==0):
        return -1
    return 1
    
comp= random.randint(0,2)
  
user=int(input("0 for snake 1 for water and -1 for gun: \n"))

score= check(comp,user)

print("you:",user)
print("computer:",comp)


if (score ==0):
    print("Its a draw")

elif (score == -1):
    print("You Lose")


else :
    print("you won")    