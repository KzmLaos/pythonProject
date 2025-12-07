total_even = 0
total_odd = 0
print("Please enter the first whole number: ")
number = int(input())
print("Please enter the second whole number: ")
number_2 = int(input())
print("Please enter the third whole number: ")
number_3 = int(input())

if number % 2 == 0:
    total_even = total_even + 1
else:
    total_odd = total_odd + 1
if number_2 % 2 == 0:
    total_even = total_even + 1
else:
    total_odd = total_odd + 1
if number_3 % 2 == 0:
    total_even = total_even + 1
else:
    total_odd = total_odd + 1

print(f"There were {total_even} even and {total_odd} odd numbers.")
