# Computer_choose="scissor"
# user_choose=input("what you want sciccor or paper or rock?\n")
# if Computer_choose==user_choose:
#     print("TIE")
# elif user_choose =="rock" and Computer_choose =="scissor":
#     print("WIN")
# elif user_choose=="scissor" and Computer_choose == "paper":
#     print("WIN")
# elif user_choose=="paper" and  Computer_choose =="rock":
#     print("WIN")
# else:
#     print("Yes!! Task win by computer_choose")

import random
Computer_choose=random.choice(["rock","paper","scissor"])
user_choose=input("what you want sciccor or paper or rock?\n")
print("computer choose is",Computer_choose)


if Computer_choose==user_choose:
    print("TIE")
elif user_choose =="rock" and Computer_choose =="scissor":
    print("WIN")
elif user_choose=="scissor" and Computer_choose == "paper":
    print("WIN")
elif user_choose=="paper" and  Computer_choose =="rock":
    print("WIN")
else:
    print("Yes!! Task win by computer_choose")