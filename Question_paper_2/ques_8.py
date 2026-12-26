##Stop on Negative Number (while & break)
total=0
while True:
    num=int(input("Enter the number : "))
    if num<0:
        break
    else:
        total+=num
        print(total)
