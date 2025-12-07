temp = float(input("Enter your body temperature: "))

if temp > 38:
    print("You have fever. Poor you!")

elif temp < 36:
    print("You have a low temperature. Seek help.")

elif temp == 37:
    print("You have a standard body temperature. Boring")
else:
    print("You either type in a wrong value or you have no fever")

print("Your temperature {}C". format(temp))