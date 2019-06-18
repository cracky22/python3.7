age = 59

# wenn <= 6 -> kostenlos
# wenn > 6 aber <= 60 -> 10€
# wenn > 60 -> 7.50€

if age <= 6:
    print("kostenlos")
elif age > 6 and age <= 60:
    print("10€")
else:
    print("7.50")
