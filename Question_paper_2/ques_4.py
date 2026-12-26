##. Simple Calculator Using Operators
print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Module")
num_1=int(input("Enter value of first number : "))
num_2=int(input("Enter value of second number :"))
if num_2>0:
    choice=input("Enter your choice (+,-,*,/,%): ")
    if choice=="+":
        print("Addition of two number :",a+b)
    elif choice=="-":
        print("Subtraction of two number : ",a-b)
    elif choice=="*":
        print("Multiplication of two number : ",a*b)
    elif choice=="/":
        print("Division of two number :",a/b)
    elif choice=="%":
        print("Module of two number :",a%b)
    else:
        print("Incorrect choice")
else:
    print("The second number is zero so calculator not working.")
