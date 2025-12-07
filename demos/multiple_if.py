age = int(input("Enter age: "))
ch = int(input("Enter number of children: "))

if age > 25 and ch > 0 and age <=55: #AND -> ALL need to be true
    print("You are a parent. Yay!")
    print(f"Next year you will be {age+1} years old")

elif age > 55 and ch > 0:
    print("Hopefully you will get support when you will be older")

elif age < 18 or ch == 0: #OR -> AT LEAST one need to be true
    print("Plenty of time to have kids. No rush")
else:
    print("You are so young :(")
    print("No matter, we will live for a long time")

