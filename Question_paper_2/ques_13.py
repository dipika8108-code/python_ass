##Count Positive and Negative Numbers (Tuple)
data=(10,-4,25,-8,19,-2,30)
count_p=0
count_n=0
for i in data:
    if i>0:
        count_p+=1
    else:
        count_n+=1
print("Count of positive value in tuple :",count_p)
print("Count of negative value in tuple : ",count_n)
        
    
