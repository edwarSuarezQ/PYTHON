
lista = [1,2,3,4,5]

"""cuadrados = []

for x in lista:
    cuadrados.append(x**2)
"""
#List Comprehension
cuadrados = [x**2 for x in lista]
print(cuadrados)

#
#Ejemplo 2: Filtrar los números pares de la lista
cuadrados = [x**2 for x in lista if x % 2 == 0]
print(cuadrados)

"""matrix = []
for _ in range(3):
    lista_interna = []
    for i in range(1,4):
        lista_interna.append(i)
    matrix.append(lista_interna)
print(matrix)"""

matrix = [[i for i in range(1,4)] for _ in range(3)]
print(matrix)