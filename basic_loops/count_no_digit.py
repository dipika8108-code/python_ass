num=123456
temp=num
count=0
while num>0:
    num=num//10
    count+=1
print("Number of digit in ",temp,"is")
print(count)
