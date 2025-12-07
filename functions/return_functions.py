def sum_weights(weight_Bop, weight_Beep):
    return weight_Bop + weight_Beep


def calc_avg_weight(weight_Bop, weight_Beep):
    return sum_weights(weight_Bop,weight_Beep)/2

def run ():
    print("What is the weight of Bop?")
    weight_Bop = int(input())
    print("What is the weight of Beep?")
    weight_Beep = int(input())
    print("What would you like to calculate (sum or average)?")
    operation = str(input())
    if operation == "sum":
        print(f"The total is {sum_weights(weight_Bop,weight_Beep)}")
    elif operation == "average":
        print(f"The total is {calc_avg_weight(weight_Bop,weight_Beep)}")
run()
#print(calc_avg_weight(7,8))

#print(sum_weights(5, 12))



