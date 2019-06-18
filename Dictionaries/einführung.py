persons = [
#{ "KEY" : "Value",  "Key" : Value (int)}
{ "name" : "Jannick", "height" : 180 },
{ "name" : "Peter", "height" : 190 },
{ "name" : "Klara", "height" : 167 }
]

for person in persons:
    print(f"Name ist {person['name']} und Körpergröße ist {person['height']}")
