def adding(lista= []):
    new_member = input("Enter new hero: ")
    lista.append (new_member)

def removing (lista = []):
    rejected = input("Enter here to be remove: ")
    if rejected in lista:
        lista.removed (rejected)

def printing (lista =[]):
    for hero in lista:
        print(f"The mighty {hero} is part of Avengers")

def run():
    avengers = []
    while True:
            opt = int(input("Avengers, Assemble!\n\n1. Add a member\n\n2. Remove a member\n\n3. Check on team\n\n4. Exit\n\nOption:  "))
            if opt == 1:
               adding(avengers)
            elif opt == 2:
               removing(avengers)
            elif opt == 3:
               printing(avengers)
            elif opt == 9:
                 break
            else:
                 print("Sort yourself out!!")

run()