##Count Vowels in a Word (String)
str=input("Enter your string value : ")
vowel="a","e","i","o","u"
count=0
for i in str:
    if i in vowel:
        count+=1
    else:
        continue
print("Count of vowel in str : ",count)
    
