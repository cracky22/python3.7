print("#########################")
print("# Gerade oder Ungerade? #")
print("#Bitte gib eine Zahl ein#")
print("#  Enter quit to exit   #")
print("#########################\n")

user_input = ""

while True:
    user_input = input(f"#$>: ")

    if user_input == "quit":
        print("\n#########################")
        print("######## Servus #########")
        print("#########################")
        break
    else:
        digit = int(user_input)

        if digit % 2 == 0:
            print(f"\nDie Zahl {digit} ist gerade\n")
        else:
            print(f"\nDie Zahl {digit} ist ungerade\n")
