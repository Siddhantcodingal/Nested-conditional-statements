Units=float(input("Enter the number of units consumed"))
if Units<=50:
    Total=(Units*2.60)+25
    print(f"The total units consumed is {Units}")
    print(f"Your total electricity bill is {Total}")
elif Units>50 and Units<=100:
    Total=(Units*3.25)+35
    print(f"The total units consumed is {Units}")
    print(f"Your total electricity bill is {Total}")
elif Units>100 and Units<=200:
    Total=(Units*5.26)+45
    print(f"The total units consumed is {Units}")
    print(f"The total units consumed is {Total}")
elif Units>200:
    Total=(Units*8.45)+75
    print(f"The total units consumed is {Units}")
    print(f"The total units consumed is {Total}")
else:
    print("Pls enter valid number of units")



