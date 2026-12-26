##Write a program to check whether an entered character is an uppercase alphabet, a lowercase
##alphabet, a digit, or a special symbol.
char=input("Enter the character value : ")
if char>="a" and char<="z":
    print("Character value in lowercase . ")
elif char>="A" and char<="Z":
    print("Character value in upercase.")
elif char>="0" and char<="9":
    print("Character value of digit .")
else:
    print("Character value is of symbol .")
