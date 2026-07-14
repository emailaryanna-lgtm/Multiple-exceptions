# Write a program to check how the exceptions and finally statement works
try:
    number=int(input("What is your number?: "))
    number2=int(input("What is your second number?: "))
    if number%number2==0:
        print("divisible")
    else:
        print("not divisible")
except Exception as e:
    print("error")
finally: print("done")