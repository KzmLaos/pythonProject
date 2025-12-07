#Definition of a ne function - scecifying what the procedure is, what is does and how is going
# so that it can be used later ( potentially multiples times)

#Parameter - data given / injected into the function
#Default parameters - assumed if nothing is provided as argument
#Return to values

def t_area(base = 1,height = 2):
    area = height* base * 0.5
    return area


x = t_area()
y = t_area(10,7) #Call to the function with arguments
z = t_area(18)
a = t_area(height=8)

print("The total of those triangles is {}".format(x+y+z+a))
print(t_area(10,10))
