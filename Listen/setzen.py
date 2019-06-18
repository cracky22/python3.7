animals = [] # empty list

animals.append("Elefant")
animals.append("Affe")
animals.append("Gans")

#an bestimmter stelle einsetzen
animals.insert(1, "Nashorn")


removedElement = animals.pop(1)
print(removedElement)

#letztes element entfernen
animals.pop()

print(animals)