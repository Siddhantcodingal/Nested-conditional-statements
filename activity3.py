print("Select your ride")
print("1.Bike")
print("2.Car")
ride=int(input("Enter your chocie of ride"))
if ride==1:
    print("Pls choose your bike")
    print("1.Yamaha")
    print("2.Royal Enfield")
    bike=int(input("Enter the choice of your bike"))
    if bike==1:
        print("You chose Yamaha.Happy riding.")
    elif bike==2:
        print("You chose Royal Enfield.Happy riding.")
    else:
        print("Pls enter a valid choice")
elif ride==2:
    print("Pls choose your car")
    print("1.Volkswagon")
    print("2.Skoda")
    car=int(input("Enter the choice of your car"))
    if car==1:
        print("You chose Volkswagon.Happy riding.")
    elif car==2:
        print("You chose Skoda.Happy riding.")
    else:
        print("Pls enter a valid choice")
else:
    print("Pls enter a valid choice")
