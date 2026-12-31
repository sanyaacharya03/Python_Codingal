
password = ("strawberry")
attempts = 0
while  attempts < 3:
    x = input("Enter a password")
    attempts = attempts + 1
    if x == password:
        print("Password is correct")
        break
    else:
        print("Password is incorrect")
    print (attempts)