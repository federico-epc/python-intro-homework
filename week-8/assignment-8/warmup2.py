try:
     a = float(input("please enter a number you want to divide: "))
     b = float(input("Please enter the divisor number: "))
     result = a/b
except ZeroDivisionError:
    print("The divisor cannot be zero. Cannot divide by zero!")
else: print(f"{result:.2f}")
