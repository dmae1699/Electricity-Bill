#Write a program to calculate the electricity bill. 
# The bill is calculated by checking the number of units 
# consumed. Suppose the user is consuming less than 50 units. 
# The per-unit cost will be 2.60, and the tax on that bill will
#  be 25. If a user is consuming more than 50 but less than 100,
#  then the per-unit cost will be 3.25, and the tax on that bill
#  will be 35. If the user is consuming more than 100 and less 
# than 200, then the per-unit cost will be 5.26, and the tax
#  will be 45. And above 200, the cost of the unit is 8.45,
#  and the tax is 75.

units = int(input("Enter how many units of electricity consumed: "))

if units<=50:
    amount = (units * 2.6)+ 25
elif units>50 and units>=100:
    amount = (units * 3.25)+ 35
elif units>100 and units>=200:
    amount = (units * 5.26)+ 45
else:
    amount = (Units * 8.45)+75

print("Your electricity bill is:",amount)