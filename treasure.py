print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice_1=input("You are at a cross.Where do you want to go?\n    Type \"left\" or \"right\".\n")
if choice_1=="left":
    choice_2=input("You have come to a sea.There is a treasure in middle of the sea.\n Type \"wait\" to wait for a friend.Type \"swim\" to swim across.")
    if choice_2=="wait":
        choice_3=input("You arrived at the treasure now you have 3 keys one is broken. \nlOne is bent and the third one is bigger than the lock itself.\nType \"broken\" to choose broken key .Type \"bent\" to choose bent key .Type \"big\" to choose bigger key ")
        if choice_3=="broken":
            print("Such a fool ,key is broken buddy how will it open the treasure. Game Over")
        elif choice_3=="big":
            print("Seriously!! how you are going to fit such a big key in a lock that's not even its size. Game Over")
        elif choice_3=="bent":
            print("Wow now you want the treasure to be locked forever the bent key will get stuck in the lock .Game Over")
        else:
            print("Yes! that's the correct answer don't always trust the developer.You WON!!")
    elif choice_2=="swim":
        print("Who the hell swims a sea . You can't wait for your friend such a snake you are .Game Over for you!!")
    else:
        print ("What do you think of yourself a developer . Game Over")
elif choice_1=="right":
    print("Not always every right is right!! Game Over")
else:
    print("Are you illiterate by any chance?. Game Over")


