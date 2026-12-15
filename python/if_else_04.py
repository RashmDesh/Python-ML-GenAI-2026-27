age=int(input("Enter your age:"))

if((age >= 0) and (age <= 10)):
    print("Free entry")
elif((age >= 11) and ( age <= 40)):
    print("1000 Rs entry fee")
elif((age >= 41) and ( age <= 65)):
    print("700 Rs entry fee")
else:
    print("500 Rs entry fee")

