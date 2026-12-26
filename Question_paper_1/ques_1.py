##Write a program to input a number and check whether it is divisible by both 5 and 11, only 5, only
##11, or neither.
num=int(input("Enter a number : "))
if num%5==0 and num%11==0:
    print("Number divisible by 5 and 11.")
elif num%5==0:
    print("Number divisible by 5 only.")
elif num%11==0:
    print("Number divisible by 11 only.")
else:
    print("Number neither divisible by 5 nor 11.")
    
