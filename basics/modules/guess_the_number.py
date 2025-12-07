import random
print("Print enter the minimum value: ")
number_min = int(input())
print("Print enter the maximum value: ")
number_max = int(input())
print(f"I am thinking of a number between {number_min} and {number_max}. Can you guess what it is?")

numberTarget = random.randint(number_min, number_max)

numberUser = int(input())

while numberTarget != numberUser:
    if numberTarget > numberUser:
        print("Your guess is too low")
        print("Try again!")
    if numberTarget < numberUser:
        print("Your guess is too high")
        print("Try again!")
    numberUser=int(input())
print("Congratulions!. You guessed my number")


