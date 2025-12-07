print("What level of brightness is required?: ")
brightness_level = int(input())
print("Adjusting brightness... ")

for brightness in range (2, brightness_level+1, 2):
    print("Beep's brightness level:", "*"*brightness)
    print("Bop's brightness level:", "*"*brightness)

print("\nAdjustments complete!")