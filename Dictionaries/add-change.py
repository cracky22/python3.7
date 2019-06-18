animal = {"name" : "Berta", "type" : "Giraffe"}
animal["type"] = "Löwe"
animal["Partner"] = {"name" : "Helmut", "type" : "Giraffe", "hasChildren" : True}

print(animal["Partner"]["hasChildren"])

print(animal)