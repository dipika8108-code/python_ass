##Write a program to input the age of three people and determine the youngest and the oldest
##among them.
p1=int(input("Enter age of first person : "))
p2=int(input("Enter age of second person :"))
p3=int(input("Enter age of third person : "))
if p1>p2 and p1>p3:
    print("Person first is oldest .")
    if p2<p3:
        print("Person second is youngest")
    else:
        print("Person third is youngest")
elif p2>p3 and p2>p1:
    print("Person second is oldest .")
    if p1<p3:
        print("Person first is youngest")
    else:
        print("Person third is youngest")
elif p3>p1 and p3>p2:
    print("Person third is oldest .")
    if p2<p1:
        print("Person second is youngest")
    else:
        print("Person first is youngest")
else:
    print("All are equal .")
