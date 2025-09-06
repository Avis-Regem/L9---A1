medic=input("Do you have a medical reason:(y or n): ")
attendance=int(input("Enter your attendance: "))

if medic=="y":
    print("Allowed!")
else:
    if attendance>=75:
        print("Allowed!")
    else:
        print("Not allowed!")
