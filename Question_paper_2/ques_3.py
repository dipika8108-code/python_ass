##Simple Grade Calculator
marks=int(input("Student's marks is : "))
if marks>=90 and marks<=100:
    print("Grade A")
elif marks>=75 and marks<90:
    print("Grade B")
elif marks>=50 and marks<75:
    print("Grade C")
elif marks<50:
    print("Fail")
else:
    print("Incorrect input")
