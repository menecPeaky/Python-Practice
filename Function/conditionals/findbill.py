# 1. Electricity Bill Calculator
# Create a program that calculates an electricity bill based on units consumed.
# Use these pricing rules:
# - First 100 units: ₩5 per unit.
# - Next 100 units (101–200): ₩8 per unit.
# - Above 200 units: ₩10 per unit.



def calculate_price():
    # TAKE INPUT
    try:
        unit_used=int(input("Enter unit used : "))
        
        #calculation
        if unit_used<=100 :
            print("The per unit price is 5 won ")
            print(f"The price of {unit_used} is : {unit_used*5} won" )
        elif unit_used>100 and unit_used<=200:
            print("The per unit price is 8 won ")
            print(f"The price of {unit_used} is : {unit_used*8} won" )
        else:
            print("The per unit price is 102 won ")
            print(f"The price of {unit_used } is : {unit_used* 10} won")

    except ValueError:
        print("Enter a unit number !!!")
        exit()

def main():
    calculate_price()
main()