month = input("Write down your month(with 3 characters):")
day = input("Write down your day(with 2 number, if it's a 1 digit number, write 0 before your number):")
if len(month) != 3 and len(day) != 2:
    print("Invalid request")
else:
    print(day, month) 