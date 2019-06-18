# schreib ein programm mit dem der nutzer employee und salary einträge anlegen kann

employee_salary_data = {}

while True:
    user_input_name = input("\nBitte gib den Namen des Mitarbeiters ein: ")
    user_input_salary = int(input("Bitte gib das Jahreseinkommen ann: "))

    # werte in liste speichern
    employee_salary_data[user_input_name] = user_input_salary

    total_employee_count = len(employee_salary_data)
    if total_employee_count >= 5:
        break

# gib die gesamte liste aus
print(employee_salary_data)