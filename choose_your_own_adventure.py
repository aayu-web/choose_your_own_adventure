name = input("type your name: ")
print("welcome to this adventure " + name)

answer = input(
    "you are on a dirt road . it has come to an end and you can go left or right which way do you want to go? "
).lower()


if answer =="left":
    answer = input("you have come to a river , you can walk around it or swim across? type walk to walk and swin to swim: ").lower()
    if answer=="swim":
        print("You swam across and got eaten by an alligator . you loose: ")

    elif answer =="walk":
        print("You walk for many miles and ran out of water you loose")



    else: print("not a valid option you loose")



elif answer =="right":
     answer= input("you came to a brige it looks wobly do you want to cross it or want to head back ?(cross/back)").lower()

     if answer=="back":
        print("you can go back and now you loose")

     elif answer =="cross":
          answer = input("you cross the bridge and met a stranger do you want to talk to him ?(yes/no)").lower()
          if answer =="yes":
              print("you talk to the tsranger and he gives you gold you win the game ")
          elif answer == "no":
                print("you ignore the stranger and he gets sad and now you loose")

          else:print("not a valid option you loose")
        



     else: print("not a valid option you loose")




else :
    print("not a valid option you loose")
print("Thankyou for trying " + name  )
