#liste = []
#dictionary = {}

students = [
{"name": "Jannick", "age" : 28, "matricle_number": 35634},
{"name": "Peter", "age" : 30, "matricle_number": 24574},
{"name": "Xenia", "age" : 38, "matricle_number": 99745}
]

for student in students:
    for key, value in student.items():
        print(f"Key: {key} und Value: {value}")