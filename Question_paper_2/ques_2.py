## Greatest of Three Numbers
a=int(input("Enter the value of first number : "))
b=int(input("Enter the value of second number : "))
c=int(input("Enter the value of third number : "))
if a>b and a>c:
    print("First number is greater than other. value is : ",a)
elif b>c and b>a:
    print("Second number is greater than other. value is : ",b)
elif c>a and c>b:
    print("Third number is greater than other. value is : ",c)
else:
    print("All number are equal")
