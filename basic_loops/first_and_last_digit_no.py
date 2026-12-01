num=int(input("Enter the value of number : "))
last=num%10
first=0
while num>0:
    digit=num%10
    num=num//10
    first=digit
print("First value of number : ",first)
print("Last value of number : ",last)
    
