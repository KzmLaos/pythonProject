print("How many numbers should I sum up?: ")
sum_up = int(input())
sum = 0
print()
total = 0
while (sum < sum_up):
    print("Please enter a number:", sum, "of", sum_up, ":")
    number = int(input())
    total = total + number
    sum = sum + 1




print(f"The answer is", total)
