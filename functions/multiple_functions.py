def display_ladder(steps):
    for i in range (steps):
        print("¦   ¦")
        print("* * *")
    print("¦   ¦")




def create_ladder():
    print("How many steps remind: \n\n")
    steps = int(input())
    display_ladder(steps)

create_ladder()



