questions=[["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
["which language is used to create fb?", "pyhton","french","javascript","none","php" ,4],
]

levels=["10000","20000","400000","60000","800000","120000","320000"]
money=0

for i in range(0,len(questions)):

    question=questions[i]
    print(f"\nQuestion for Rs.{levels[i]}")
    print(f"A.{question[1]}        B.{question[2]}")
    print(f"C.{question[3]}         D.{question[4]}")

    reply=int(input("Enter Your Answer (1-4) or 0 to quit:\n"))

    if (reply==0):
        money=levels[i-1]
        break
    if(reply == question[-1]):
     print(f"Correct answer, you have won Rs. {levels[i]}")
    if(i==4):
        money=10000
    elif(i==9):
        money=320000
    elif(i==12):
        money=10000000

    else:
        print("wrong answer !...")            

print(f"Your take home money is {money}")



import time
print("welcome to kaun banega crorepati!..")
time.sleep(1)
print("Here is a question of rupees 1000")
time.sleep(1)

question=["who is the national bird of india??"]

options={"A":"Peacock",
         "B":"Pigeon",
         "C":"Swift",
         "D":"Eagle"
         }

print(f"\nQuestions {question}\n")

for key ,value in options.items():
 print(f"{key}.{value}")

answer= input("\nEnter Your answer (A/B/C/D):" ).strip().upper()


correct_answer="A"

if answer==correct_answer:
 print("Correct! YOU Won 1000 rupees....")

else:
 print(f"Sorry Your answer is wrong .Correct Answer is:{correct_answer}{options[correct_answer]}.") 


