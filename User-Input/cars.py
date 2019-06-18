cars = ["BMW", "Audi", "Marcedes", "Volkswagen", "Toyota", "Hyundai"]

user_car = input("Nach welchem Auto suchst du? ")

if user_car in cars:
    print(f"Wir haben einen {user_car} gefunden!")
else:
    print(f"Wir kennen keinen {user_car}!")