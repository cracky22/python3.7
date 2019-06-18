banned_users = {
    "Jannick" : False,
    "Peter" : True, # auskommentieren für funktion
    "Karl" : False    
}

user = "Peter"

print(banned_users.get(user, False))