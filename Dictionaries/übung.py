# lege eine liste mit mitarbeitern an
# jeder mitarbeiter hat einen namen, eine berufsbezeichnung und ein gehalt
# füge der liste 5 mitarbeiter hinzu
employees = [
    {"name": "Jannick", "job_title": "Software Developer", "salary": 50_000},    
    {"name": "Peter", "job_title": "CEO", "salary": 75_000},
    {"name": "Xenia", "job_title": "Marketing Expert", "salary": 45_000},
    {"name": "Marc", "job_title": "CTO", "salary": 70_000},
    {"name": "Lukas", "job_title": "Student", "salary": 30_000},
]



# rechne das gehalt aller mitarbeiter zusammen (schleife)


total_salary = 0

for employee in employees:
    total_salary += employee["salary"]

print(total_salary)