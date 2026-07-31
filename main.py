

units = int(input("Enter how many units of electricity consumed: "))

if units<=50:
    amount = (units * 2.6)+ 25
elif units>50 and units>=100:
    amount = (units * 3.25)+ 35
elif units>100 and units>=200:
    amount = (units * 5.26)+ 45
else:
    amount = (units * 8.45)+75

print("Your electricity bill is:",amount)