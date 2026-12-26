##Write a program to input the number of days a library book is returned late and calculate the fine
##according to the following rules:
##First 5 days: Rs. 2 per day
##6 to 10 days: Rs. 5 per day
##Above 10 days: Rs. 10 per day
##Above 30 days: Display a message that the library membership is canceled.
day=int(input("Enter number of days : "))
if day<=5:
    print("Fine to pay : ",day*2)
elif day>=6 and day<=10:
    print("Fine to pay :",day*5)
elif day>10 and day<=30:
    print("Fine to pay : ",day*10)
elif day>30:
    print("Display a message that the library membership is canceled.")
