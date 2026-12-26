##. Sum and Largest Number in a List (List)
ls=[12,45,7,89,23,56]
sum1=0
max1=ls[0]

for i in ls:
    sum1+=i
    if i>max1:
        max1=i
print(max1)
print(sum1)
