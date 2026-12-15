# Write a program that asks the user to enter a positive integer and checks whether it is a prime number.
# Requirements:
# - A prime number is divisible only by 1 and itself.
# - If the number is prime, print "Prime number".
# - Otherwise, print "Not a prime number".19
# - Numbers less than 2 are not prime.


# my logic 
def primenumfinder():
    inputnum=int(input("Enter a number "))
    if(inputnum>=2):
        flash=2
        for i in range(2,inputnum):
            if((inputnum%i)!=0):
                flash+=1
        if(flash==inputnum):
            print("prime numer")
        else:
            print("not prime number")

def main():
    primenumfinder()
main()


# def primenumfinder():
#     inputnum=int(input("Enter a number "))
#     if(inputnum>=2):
#         flag=True
#         for i in range(2,inputnum-1):
#             if(inputnum%i==0):
#                 flag=False
#                 break
#         if(flag):
#             print("Prime number")
#         else:
#             print("Not a prime number")

# def main():
#     primenumfinder()
# main()