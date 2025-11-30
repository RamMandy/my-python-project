name = input("Enter your name : ")

if len(name) < 3:
    print("Name must be at least 3 char length")
elif len(name) > 50:
    print("Name can be a max of 50")
else:
    print("Name looks good!")