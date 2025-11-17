'''
1 for snake
-1 for water
0 for gun
'''
import random

computer= random.choice([1,0,-1]) #Picks one random element from a sequence (like a list, tuple, or string).
youstr=input("enter your choice: ")

youDict= {"s":1,"w":-1,"g":0}

reverseDict={1:"snake",-1:"water",0:"gunn"}

you = youDict[youstr]

print(f"you chose {reverseDict[you]}\n Computer chose {reverseDict[computer]}")

if (computer==  you):
    print("it's a draw")

else:
    if((computer-you) ==-1 or ( computer-you)==2):
        print("you lose!")

    else:
        print("you win!")
    

    
 



  





    # if(computer== -1 and you == 1):
    #     print("you win!")

    # elif(computer== -1 and you ==0):
    #     print("you lose !")

    # elif(computer== 1 and you == -1):
    #     print("you lose!")

    # elif(computer== 1 and you ==0):
    #     print("you win !")

    # elif(computer== 0 and you ==-1):
    #     print("you win !")

    # elif(computer== 0 and you ==1):
    #     print("you lose !")

    # else:
    #     print("something went wrong! ")
