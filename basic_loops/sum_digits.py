num=int(input("Enter the value of number : "))
count=0
sum1=0
while num>0:
    digit=num%10
    count+=1
    sum1=sum1+digit
    num=num//10
print("Sum of number : ",sum1)
