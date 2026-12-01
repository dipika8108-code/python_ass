num=int(input("Enter the number : "))
proper=0
for i in range(1,num):
    fact=num%i
    if fact==0:
        proper+=i
print(proper)
if proper==num:
    print("It is a perfect number")
else:
    print("It is not a perfect number ")
    
