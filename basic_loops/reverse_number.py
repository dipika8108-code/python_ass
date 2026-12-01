num=int(input("Enter the value of number : "))
reverse=0
while num>0:
    digit=num%10
    num=num//10
    reverse=reverse*10+digit
print("Reverse number : ",reverse)
    
