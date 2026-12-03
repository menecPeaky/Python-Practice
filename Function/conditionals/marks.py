# 2. Student Grading System
# Ask the user to enter marks for three subjects.
# Requirements:
# - Calculate the average.
# - If any subject has marks below 40, print "Fail".
# - Otherwise, assign grades based on average:
# Average	Grade
# 90–100	A
# 80–89	B
# 70–79	C
# 60–69	D
# Below 60	E
# Also, if marks are below 0 or above 100, print "Invalid marks".

#Take input
def input_of_subjects():
    try:
        math_marks=float(input("Enter marks of math : "))
        physics_marks=float(input("Enter marks of physics : "))
        chemestry_marks=float(input("Enter marks of chemestry : "))
        return math_marks,physics_marks,chemestry_marks
    except ValueError:
        print("wrong input")
        exit()

def fail(m,p,c):
    # m=math marks, p = physics marks , c = chemestry marks 
    if(m<40 or p<40 or c<40):
        print("fail !!!")

def grade(math,physics,chemestry):
    if((math>0 and math<=100) and (physics>0 and physics<=100) and (chemestry>0 and chemestry<=100)):

        #calculate average
        average =(math+physics+chemestry)/3

        #grading
        
        if(90>= average <=100):
            print("A")
        elif(average>=80 and average<=89):
            print("B")
        elif(average>=70 and average<=79):
            print("C")
        elif(average>=60 and average<=69):
            print("D")
        else:
            print("E")
    else:
        print("The number is too small or large")
        exit()

def main():
    math,physics,chemestry=input_of_subjects()
    fail(math,physics,chemestry)
    grade(math,physics,chemestry)



main()
