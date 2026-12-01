num=int(input("Enter a number : "))
number=num
fact=1
temp=0
while num>0:
    digit=num%10
    for i in range(1,digit):
        digit*=i
    temp=temp+digit
    num=num//10
print(temp)
print(number)
if temp==number:
    print("It is strong number")
else:
    print("It is not strong number")
