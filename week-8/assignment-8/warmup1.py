while True:							# Keeps the loop running indefinitely or until finds a "break".    
    try:							# try/excet loop to catch when something other than a number is input.
        number = float(input("please enter a number: "))	# Asks the user to enter any number and converts it into a float
    
    except ValueError:
        print("Please enter a number, do not use letters. Try again")  

    else: 
        print(number)						# Prints the number entered correctly
        break							# Breaks the loop.
