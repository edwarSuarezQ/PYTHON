lista_nombre = ["edwar","juan","jaime"]

"""for indice in range(3):
    print(indice, lista_nombre[indice])"""

#forma optima:
for indice,valor in enumerate(lista_nombre):
    print(indice,valor)
#la funcion enumerate por cada iteracin devuelve una tupla