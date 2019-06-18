# liste mit 10.000 werten anlegen
digits = list(range(1,1_000))

# zwei leere listen 
list_a = []
list_b = []

# für jeden wert in der liste checken, ob wert durch 5 teilbar ist
# wenn wert durch 5 teilbar ist -> add to list a
# wenn above false -> add to list b
for digit in digits:
    if digit % 5 == 0:
        list_a.append(digit)
    else:
        list_b.append(digit)

print("durch 5 teilbar")
for resultdigit in list_a:
    print(resultdigit)
#print(list_a)
print("nicht durch 5 teilbar")
for resultdigit in list_b:
    print(resultdigit)
#print(list_b)
