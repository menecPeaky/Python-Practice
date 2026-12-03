# Multiplication Table Generator
# Write a program that:
# 1. Takes a number from the user.
# 2. Takes the ending multiplier.
# 3. Generates the multiplication table.
# 4. Prints only the results that are even.

def multiplyer():
    try:
        
        num=int(input("Enter a number "))
        end_num=int(input("Enter ending "))
        for i in range(2,end_num+1,2):
          
            print(f"{num} X {i} = {num*i}")
            
    except ValueError:
        print("enter a valid number")

def main():
    multiplyer()
main()