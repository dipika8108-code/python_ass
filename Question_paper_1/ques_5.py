##Write a program to build a simple menu-driven calculator using if-elif-else that performs
##addition, subtraction, multiplication, division, or modulus based on the user's choice.
num_1=int(input("Enter the value of first number : "))
num_2=int(input("Enter the value of second number : "))
print("1.Addition\n2.Subtraction \n3.Multiplication \n4.Division \n5.Modulus")
choice=int(input("Enter your choice : "))
if choice==1:
    print("Addition of two number is ",num_1+num_2)
elif choice==2:
    print("Subtraction of two number is ",num_1-num_2)
elif choice==3:
    print("Multiplication of two  number is",num_1*num_2)
elif choice==4:
    print("Division of two number is ",num_1/num_2)
elif choice==5:
    print("Modulus of two number is ",num_1%num_2)
else:
    print("Incoorect choice")
