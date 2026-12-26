##Separate Even and Odd Numbers (List)
nums=[10,15,22,33,40,51,64]
even_lst=[]
odd_lst=[]
for i in nums:
    if i%2==0:
        even_lst.append(i)
    else:
        odd_lst.append(i)
print("Even number list :",even_lst)
print("Odd number list : ",odd_lst)
