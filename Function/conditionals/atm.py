# Create a simple ATM program.
# Starting balance: ₩50,000.
# Ask the user how much money they want to withdraw.
# Conditions:
# - If the withdrawal amount is less than or equal to zero, print "Invalid amount".
# - If the amount is greater than the balance, print "Insufficient balance".
# - If the amount is not divisible by 1,000, print "Enter multiples of 1000".
# - Otherwise, deduct the amount and display the remaining balance.
# Challenge: Make sure the conditions are checked in the correct order.

#Starting balance = 50000won
balance=50000

def withdraw_amount():
    try:
        withdraw_amount=int(input("enter withdraw amount : "))
        if(withdraw_amount<=0):
            print("invalid number")
        elif(withdraw_amount>50000):
            print("insufficient balance")
        elif(withdraw_amount%1000):
            print("enter multiples of 1000")
        else:
            print("your aount is accepted")
            print(f"{50000 - withdraw_amount} your remaining amount ")
             
    except ValueError:
        print("Please enter a number divisible by 1000")

def main():
    withdraw_amount()
main()