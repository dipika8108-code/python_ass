num=int(input("Enter the number : "))
print("Factor of ", num,":")

for i in range(1,num):
    fact=num%i
    if fact==0:
        print(i)
