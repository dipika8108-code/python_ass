## Write a program to input a month number (1–12) and print the total number of days in that month
##(consider February as 28 or 29 days based on whether the entered year is a leap year).
month=input("Enter month number (1-12) :")
day31="1","3","5","7","8","10","12"
day30="4","6","9","11"
if month in day31:
    print("Month has 31 days")
elif month in day30:
    print("Month has 30 days")
elif month==2:
    year=int(input("Enter the year:"))
    if year%4==0 and year%100!=0 or year%400==0:
        print("Month has 29 days")
    else:
        print("Month has 28 days")
else:
    print("Incorrect input")
