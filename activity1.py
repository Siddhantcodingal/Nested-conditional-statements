med=input("Do you have any medical cause?(Y/N)")
if med=="Y" or med=="y":
    print("You are allowed to take the exam") 
else:
    attendance=float(input("Enter your attendance"))
    if attendance>=75:
        print("You are elgible to take the exam")
    else:
        print("You are not eligible to take the exam")
