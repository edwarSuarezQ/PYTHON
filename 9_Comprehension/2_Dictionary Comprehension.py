lista = [1,2,3,4,5]

cuadrados_dick = {}

for x in lista:
    cuadrados_dick[x]= x** 2

print(cuadrados_dick)

#Dictionary Comprehension
cuadrados_dick = {x:x ** 2 for x in lista}
print(cuadrados_dick)