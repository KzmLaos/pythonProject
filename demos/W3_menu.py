print("Please choose the following options:\n1. Nice message\n2. Area of a rectangle\n3. Area of a triangle\n4. Times table\n5. Exit" )
opt = int(input())

if opt == 1:
    print("You look so great")
elif opt == 2:
    h = float(input("Enter height: "))
    b = float(input("Enter base: "))
    print(f"The area of this rectangle is {h*b}")
elif opt == 3:
    h = float(input("Enter height: "))
    b = float(input("Enter base: "))
    print(f"The area of this triangle is {h*b/2}")
elif opt == 4:
    n = int(input("Enter the whole number: "))
    for i in range (1,11):
        print(f"{n}*{i}= {n*i}")

    print("That's all folks!")
elif opt == 5:
    breakpoint

else:
    print("Whoooops, no such an option!")