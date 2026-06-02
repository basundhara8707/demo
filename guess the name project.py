print("GUESS THE NUMBER")
import random
r_num=random.randint(1,1000)
while True:
    user_choice=input("enter your number or quite")
    if (user_choice=="quite"):
        break
    user_choice=int(user_choice)
    if r_num==user_choice:
        print(" you are genius")
        break
    elif r_num>user_choice:
        print("good guess!! choose greater number")
    elif r_num<user_choice:
        print("good guess!! choose small number")
    
print("^^^^^^^^%%%%%$$$$$$$$____GAME OVER____$$$$$$$$%%%%^^^^^^^^")


