lista = [1,2,3,4,5]

cuadrado_set = set()

for x in lista:
    cuadrado_set.add(x**2)

print(cuadrado_set)

cuadrado_set = {x**2 for x in lista}
print(cuadrado_set)