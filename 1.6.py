n=int(input("Check if your number will be divided for 3 fully: "))
if n%3==0:
    print("Your number can be divided by 3: "+str(round(n/3)))
else:
    print(False)